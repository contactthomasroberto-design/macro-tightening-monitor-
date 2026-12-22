# Avocat du diable : lever le derisk ×0,90 maintenant

Comité du 22/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Avocat : `us-equity-analyst`, contre le maintien du derisk (archive/committee_actions.csv). Source : data/cache/results/live/portfolio.pkl (prix du 22/12). J'ai refait la cible avec le même code, avec et sans derisk ; ma version avec derisk retrouve celle du fichier. Aucune recherche web.

## 1. La thèse

- La condition « S&P 500 au-dessus de 7 300 » est remplie. Depuis, l'OAS HY est à 3,57 (−28 pb sur un mois) et le VIX à 17,35 (docs/research/macro/latest.md).
- Le derisk ne touche pas SPY, qui reste à 20,6 % dans les deux cas. SPY fait pourtant la plus grosse perte du scénario (−6,2 % de la VL). Le derisk coupe RSP (−2,0 pts), SOXX (−1,5) et VNQ (−0,8), et ajoute SHY (+3,6). L'exposition actions nette passe de 58,9 % à 54,4 %.
- Dans ce scénario, le 60/40 perd −20,7 %.

## 2. Le recalcul

- **Le stress crédit n'a pas baissé avec l'OAS.** Le scénario applique des chocs fixes : HYG −20 %, SPY −30 % (config/stress_scenarios.yaml). L'OAS n'y entre pas. Avec le derisk, la perte passe de −13,8 % (18/12) à **−14,4 %**, couverture de queue comprise. On reste au-dessus du seuil de levée de 14 %.
- **Sans derisk : −16,5 %.** À ×0,95 : −15,4 %.
- **L'estimation proportionnelle ne tient pas.** Elle donnerait aujourd'hui −16,0 % (−14,4 / 0,9). Le derisk passe par la contrainte de volatilité de l'optimiseur, pas par une simple mise à l'échelle des poids. Le −15,3 % du 18/12 sous-estimait le dépassement.

## 3. Le coût

Méthode : écart des poids (cible sans derisk moins cible avec, calculées aujourd'hui) multiplié par le rendement de chaque actif entre les clôtures du 15/12 et du 22/12 (snapshot/live/data.parquet). Poids fixes, sans frais.

- **Coût contrefactuel : environ 0,3 pt de VL** (0,32), dont 0,14 pt sur SOXX et 0,08 pt sur RSP.
- **Coût réel : à peu près nul.** Le livre n'a reçu le derisk qu'au rééquilibrage du 21/12 (archive/portfolio_book.csv). Le 22/12, il a évité 0,08 pt de perte.

## Preuve contre moi

Sans derisk, le stress crédit serait à −16,5 % : 1,5 point au-delà de la limite, et pire que l'estimation du 18/12. Même un demi-derisk dépasse la limite. Le coût de 0,3 pt est contrefactuel, et le livre ne l'a pas payé.

**Recommandation de l'avocat : maintenir.**

## Réponse de risk-manager

La limite de 15 % borne la perte dans un scénario fixé d'avance. Ce n'est pas une prévision de spreads. Le recul de l'OAS ne change pas les chocs du scénario. Avec le derisk, le stress s'est même aggravé, de −13,8 % à −14,4 %. Sans lui, la perte serait de −16,5 %. Lever le derisk reviendrait donc à choisir de dépasser la limite. Pour tout renouvellement après le 29/12, la condition de levée doit porter sur la limite : le stress recalculé sans l'action doit passer sous 15 %. Si le scénario paraît trop sévère, il faut proposer d'en changer, ouvertement, et non lever le derisk.

## Suite donnée par le CIO

Le derisk ×0,90 est maintenu jusqu'à son échéance du 29/12. L'avocat du diable lui-même conclut à le maintenir, une fois le stress mesuré : sans derisk, le scénario « crise de crédit » coûte −16,5 % de la VL ; avec, −14,4 % (dernier calcul) ; à ×0,95, −15,4 %. Seul ×0,90 tient la limite de 15 %. L'estimation proportionnelle du 18/12 (−15,3 % sans derisk) sous-estimait le dépassement ; elle est corrigée dans la note du soir. Le stress ne baisse pas avec l'OAS HY, car les chocs du scénario sont fixes : la condition de levée « stress recalculé sous 14 % » ne peut donc pas être remplie par une détente du marché, seulement par un changement du livre. Point pour le comité du 29/12 : à l'échéance, le livre reviendra à −16,5 % si rien ne change ; la question d'une nouvelle action (14 jours au plus, motif recalculé) devra être posée ce jour-là, sur un stress recalculé.
