"""Extra free public sources for the macro bulletin, outside the model's catalogue (config/series.yaml):
they feed research only, never the model's weights.

- SNB policy rate (data.snb.ch cube snboffzisa) and Bank of England Bank Rate (BoE database, IUDBEDR);
- OECD composite leading indicators, amplitude adjusted, for ten economies (sdmx.oecd.org);
- EIA weekly US stocks: crude excluding SPR, gasoline, distillate (eia.gov history files) and natural gas
  in storage, lower 48;
- US Treasury auctions, results and announced (api.fiscaldata.treasury.gov);
- CFTC disaggregated futures: managed-money net position in the main commodities (publicreporting.cftc.gov);
- FRED release calendar (official dates, needs the FRED key held in the GitHub secret).

Parsing functions are pure, so they are tested on fixed text; fetching goes through macro.data.http.get.
"""

from __future__ import annotations

import io
import os
import re

import numpy as np
import pandas as pd

from macro.data.http import get

SNB_CUBE = "https://data.snb.ch/api/cube/snboffzisa/data/csv/en"
BOE_CSV = "https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp"
OECD_CLI = "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI/{areas}.M.LI...AA...H"
EIA_XLS = "https://www.eia.gov/dnav/{grp}/hist_xls/{key}w.xls"
AUCTIONS = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
CFTC_DISAGG = "https://publicreporting.cftc.gov/resource/72hh-3qpy.json"
FRED_RELEASE_DATES = "https://api.stlouisfed.org/fred/releases/dates"

OECD_AREAS = {
    "USA": "États-Unis",
    "DEU": "Allemagne",
    "FRA": "France",
    "ITA": "Italie",
    "GBR": "Royaume-Uni",
    "JPN": "Japon",
    "CHN": "Chine",
    "IND": "Inde",
    "BRA": "Brésil",
    "KOR": "Corée",
}
EIA = {
    "WCESTUS1": ("pet", "Pétrole brut hors réserve stratégique (milliers de barils)"),
    "WGTSTUS1": ("pet", "Essence (milliers de barils)"),
    "WDISTUS1": ("pet", "Distillats (milliers de barils)"),
    "NW2_EPG0_SWO_R48_BCF": ("ng", "Gaz naturel en stock, 48 États (milliards de pieds cubes)"),
}
CFTC_COMMODITIES = {
    "067651": "Pétrole WTI (NYMEX)",
    "023651": "Gaz naturel (NYMEX)",
    "088691": "Or (COMEX)",
    "084691": "Argent (COMEX)",
    "085692": "Cuivre (COMEX)",
    "002602": "Maïs (CBOT)",
    "005602": "Soja (CBOT)",
    "001602": "Blé (CBOT)",
}


# ------------------------------------------------------------------------------------------- parsers
def parse_snb(text: str, code: str = "LZ") -> pd.Series:
    """SNB cube CSV (semicolon separated, a few header lines) -> monthly series of dimension `code`."""
    lines = text.lstrip("﻿").splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.startswith('"Date"'))
    df = pd.read_csv(io.StringIO("\n".join(lines[start:])), sep=";")
    df = df[df["D0"] == code].dropna(subset=["Value"])
    return pd.Series(pd.to_numeric(df["Value"]).values, pd.to_datetime(df["Date"]), name=code).sort_index()


def parse_boe(text: str) -> pd.Series:
    """BoE database CSV: 'DATE,IUDBEDR' with dates like '14 Dec 2026'."""
    df = pd.read_csv(io.StringIO(text))
    return pd.Series(
        pd.to_numeric(df.iloc[:, 1]).values, pd.to_datetime(df.iloc[:, 0], format="%d %b %Y")
    ).sort_index()


def parse_oecd(text: str) -> pd.DataFrame:
    """OECD SDMX csvfile -> wide monthly frame, one column per area code."""
    df = pd.read_csv(io.StringIO(text))
    df["date"] = pd.to_datetime(df["TIME_PERIOD"])
    return df.pivot_table(index="date", columns="REF_AREA", values="OBS_VALUE").sort_index()


def parse_eia_xls(content: bytes) -> pd.Series:
    """EIA history workbook: sheet 'Data 1', two header rows under the title, then date and value."""
    df = pd.read_excel(io.BytesIO(content), sheet_name="Data 1", header=None, skiprows=3)
    df = df.iloc[:, :2].dropna()
    return pd.Series(pd.to_numeric(df.iloc[:, 1]).values, pd.to_datetime(df.iloc[:, 0])).sort_index()


def parse_auctions(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows).replace("null", np.nan)
    for c in (
        "offering_amt",
        "bid_to_cover_ratio",
        "high_yield",
        "high_investment_rate",
        "indirect_bidder_accepted",
        "direct_bidder_accepted",
        "primary_dealer_accepted",
        "total_accepted",
    ):
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["auction_date"] = pd.to_datetime(df["auction_date"])
    tips = df.get("inflation_index_security", pd.Series("No", index=df.index)).astype(str).eq("Yes")
    frn = df.get("floating_rate", pd.Series("No", index=df.index)).astype(str).eq("Yes")
    df["security_type"] = np.where(tips, "TIPS", np.where(frn, "FRN", df["security_type"]))
    df["security_term"] = df["security_term"].map(nominal_term)
    return df


def nominal_term(term: str) -> str:
    """'29-Year 10-Month' (a reopening) -> '30-Year'; '17-Week' and '5-Year' unchanged."""
    m = re.match(r"(\d+)-Year(?: (\d+)-Month)?", str(term))
    if not m:
        return str(term)
    years = int(m.group(1)) + int(m.group(2) or 0) / 12
    return f"{round(years)}-Year"


def parse_cftc_disagg(rows: list[dict]) -> pd.DataFrame:
    """Rows of the disaggregated report -> date, code, managed-money net and open interest."""
    df = pd.DataFrame(rows)
    out = pd.DataFrame(
        {
            "date": pd.to_datetime(df["report_date_as_yyyy_mm_dd"]),
            "code": df["cftc_contract_market_code"].str.strip(),
            "net": pd.to_numeric(df["m_money_positions_long_all"])
            - pd.to_numeric(df["m_money_positions_short_all"]),
            "oi": pd.to_numeric(df["open_interest_all"]),
        }
    )
    return out.sort_values("date")


# ------------------------------------------------------------------------------------------- analytics
def auction_table(df: pd.DataFrame, n: int = 6) -> pd.DataFrame:
    """Completed auctions of the last month with bid-to-cover and indirect / dealer shares against the
    average of the `n` previous auctions of the same security type and term."""
    done = df.dropna(subset=["bid_to_cover_ratio"]).sort_values("auction_date")
    done = done.assign(
        indirect=done["indirect_bidder_accepted"] / done["total_accepted"],
        dealer=done["primary_dealer_accepted"] / done["total_accepted"],
        rate=done["high_yield"].fillna(done.get("high_investment_rate")),
    )
    rows = []
    last = done["auction_date"].max() if len(done) else None
    for (typ, term), g in done.groupby(["security_type", "security_term"]):
        g = g.sort_values("auction_date")
        for i in range(len(g)):
            r = g.iloc[i]
            if last is None or r["auction_date"] < last - pd.Timedelta(days=31):
                continue
            prev = g.iloc[max(0, i - n) : i]
            rows.append(
                {
                    "date": r["auction_date"].date().isoformat(),
                    "type": typ,
                    "term": term,
                    "amount_bn": r["offering_amt"] / 1e9,
                    "rate": r["rate"],
                    "btc": r["bid_to_cover_ratio"],
                    "btc_prev": prev["bid_to_cover_ratio"].mean() if len(prev) else np.nan,
                    "indirect": r["indirect"],
                    "indirect_prev": prev["indirect"].mean() if len(prev) else np.nan,
                    "dealer": r["dealer"],
                    "dealer_prev": prev["dealer"].mean() if len(prev) else np.nan,
                }
            )
    return pd.DataFrame(rows).sort_values("date", ascending=False) if rows else pd.DataFrame()


def upcoming_auctions(df: pd.DataFrame, today: pd.Timestamp) -> pd.DataFrame:
    up = df[(df["auction_date"] >= today) & df["bid_to_cover_ratio"].isna()].sort_values("auction_date")
    return pd.DataFrame(
        {
            "date": up["auction_date"].dt.date.astype(str),
            "type": up["security_type"],
            "term": up["security_term"],
            "amount_bn": up["offering_amt"] / 1e9,
        }
    )


def positioning_table(df: pd.DataFrame, names: dict[str, str], years: int = 3) -> pd.DataFrame:
    """Managed-money net per commodity: latest, change on the week, share of open interest, and its
    percentile over the last `years`."""
    rows = []
    for code, name in names.items():
        g = df[df["code"] == code].groupby("date")[["net", "oi"]].sum().sort_index()
        if len(g) < 10:
            continue
        g = g[g.index >= g.index[-1] - pd.DateOffset(years=years)]
        last = g.iloc[-1]
        rows.append(
            {
                "commodity": name,
                "date": g.index[-1].date().isoformat(),
                "net": float(last["net"]),
                "d1w": float(last["net"] - g["net"].iloc[-2]),
                "share_oi": float(last["net"] / last["oi"]) if last["oi"] else np.nan,
                "pct": float((g["net"] <= last["net"]).mean()),
                "start": g.index[0].date().isoformat(),
            }
        )
    return pd.DataFrame(rows)


def seasonal_gap(s: pd.Series, years: int = 5) -> dict | None:
    """Weekly stock against the average of the same week over the previous `years` (the usual way
    inventories are read): level, gap in % and change on the week."""
    s = s.dropna()
    if len(s) < 52 * years + 2:
        return None
    last_d = s.index[-1]
    same = []
    for k in range(1, years + 1):
        d = last_d - pd.DateOffset(years=k)
        near = s[(s.index >= d - pd.Timedelta(days=3)) & (s.index <= d + pd.Timedelta(days=3))]
        if len(near):
            same.append(float(near.iloc[0]))
    if not same:
        return None
    avg = float(np.mean(same))
    return {
        "date": last_d,
        "value": float(s.iloc[-1]),
        "d1w": float(s.iloc[-1] - s.iloc[-2]),
        "avg5": avg,
        "gap": float(s.iloc[-1] / avg - 1),
    }


# ------------------------------------------------------------------------------------------- fetchers
def fetch_snb() -> pd.Series:
    return parse_snb(get(SNB_CUBE).text)


def fetch_boe() -> pd.Series:
    params = {
        "csv.x": "yes",
        "SeriesCodes": "IUDBEDR",
        "CSVF": "TN",
        "UsingCodes": "Y",
        "Datefrom": "01/Jan/2000",
    }
    return parse_boe(get(BOE_CSV, params).text)


def fetch_oecd(start: str = "2000-01") -> pd.DataFrame:
    url = OECD_CLI.format(areas="+".join(OECD_AREAS))
    return parse_oecd(
        get(url, {"startPeriod": start, "dimensionAtObservation": "AllDimensions", "format": "csvfile"}).text
    )


def fetch_eia(key: str) -> pd.Series:
    return parse_eia_xls(get(EIA_XLS.format(grp=EIA[key][0], key=key)).content)


def fetch_auctions(since: str) -> pd.DataFrame:
    fields = (
        "auction_date,security_type,security_term,offering_amt,bid_to_cover_ratio,high_yield,high_investment_rate,"
        "indirect_bidder_accepted,direct_bidder_accepted,primary_dealer_accepted,total_accepted,"
        "inflation_index_security,floating_rate"
    )
    params = {
        "filter": f"auction_date:gte:{since}",
        "sort": "-auction_date",
        "page[size]": 1000,
        "fields": fields,
    }
    return parse_auctions(get(AUCTIONS, params).json()["data"])


def fetch_cftc_disagg(since: str) -> pd.DataFrame:
    codes = ",".join(f"'{c}'" for c in CFTC_COMMODITIES)
    params = {
        "$where": f"cftc_contract_market_code in({codes}) AND report_date_as_yyyy_mm_dd >= '{since}'",
        "$select": "report_date_as_yyyy_mm_dd,cftc_contract_market_code,m_money_positions_long_all,"
        "m_money_positions_short_all,open_interest_all",
        "$limit": 50000,
    }
    return parse_cftc_disagg(get(CFTC_DISAGG, params).json())


FRED_SERIES_RELEASE = "https://api.stlouisfed.org/fred/series/release"
# Series whose official release we track; FRED itself says which release each belongs to (no hard-coded ids).
WATCH_SERIES = {
    "CPIAUCSL": "Inflation (CPI)",
    "PAYEMS": "Emploi (rapport mensuel)",
    "GDPC1": "PIB",
    "PCEPI": "Revenus et dépenses des ménages (PCE)",
    "PPIFIS": "Prix à la production (PPI)",
    "RSAFS": "Ventes au détail",
    "INDPRO": "Production industrielle",
    "ICSA": "Inscriptions au chômage",
    "JTSJOL": "Offres d'emploi (JOLTS)",
    "HOUST": "Mises en chantier",
    "DFEDTARU": "Fed (communiqué du FOMC)",
    "UMCSENT": "Sentiment des consommateurs (Michigan)",
    "DGORDER": "Commandes de biens durables",
    "ECIALLCIV": "Indice du coût de l'emploi",
}


def fetch_release_calendar(today: pd.Timestamp, days: int = 14) -> pd.DataFrame:
    """Official FRED release dates over the next `days` for the releases of WATCH_SERIES
    (needs FRED_API_KEY, held in the GitHub secret; empty without it)."""
    key = os.environ.get("FRED_API_KEY")
    if not key:
        return pd.DataFrame()
    watch: dict[int, str] = {}
    for sid, label in WATCH_SERIES.items():
        try:
            rel = get(FRED_SERIES_RELEASE, {"series_id": sid, "api_key": key, "file_type": "json"}).json()[
                "releases"
            ][0]
            watch.setdefault(int(rel["id"]), label)
        except Exception:  # noqa: BLE001 - one missing series must not drop the calendar
            continue
    params = {
        "api_key": key,
        "file_type": "json",
        "realtime_start": today.date().isoformat(),
        "realtime_end": (today + pd.Timedelta(days=days)).date().isoformat(),
        "include_release_dates_with_no_data": "true",
        "sort_order": "asc",
        "limit": 1000,
    }
    return parse_release_dates(get(FRED_RELEASE_DATES, params).json(), watch)


def parse_release_dates(js: dict, watch: dict[int, str] | None = None) -> pd.DataFrame:
    rows = js.get("release_dates", [])
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df = df.rename(columns={"release_id": "id", "release_name": "name"})[["date", "id", "name"]]
    if watch is not None:
        df = df[df["id"].isin(watch)].assign(name=lambda d: d["id"].map(watch))
    return df.drop_duplicates().sort_values(["date", "name"]).reset_index(drop=True)
