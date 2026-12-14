# Cahier des charges - Jalon 1

**Projet :** P90 empirique de centrales solaires et dimensionnement de la dette

**Cours :** DATA, option DDEFi - Centrale Méditerranée

**Équipe :** AZEVEDO FERREIRA Isabella, ROCO BARRAZA Ignacio, SAN MARTIN Lukas

**Dépôt :** PROJET_Data_DDEFI_001 – fichier `docs/cahier-des-charges.md` (+ `.docx`)

---

## 1. La question en une phrase

**Dans quelle mesure le P90 des rapports de production des centrales photovoltaïques au sol de plus de 5 MWac aux États-Unis reflète-t-il effectivement le risque de sous-performance sur une année d'exploitation complète, et quelles implications son éventuel biais devrait-il avoir sur les décisions de dimensionnement de la dette des projets ?**

| Une décision | Une mesure | Un périmètre | Un responsable |
|---|---|---|---|
| Garder le P90 du rapport, l'abaisser, ou réduire la dette | Part des centrales-années sous le P90 ; dette en trop ou en moins ($/MW) | Centrales PV au sol de plus de 5 MWac aux États-Unis, années d'exploitation complètes | L'analyste project finance, et le comité de crédit qui signe le montant |

---

## 2. Contexte

Les prêteurs dimensionnent la dette d'une centrale solaire sur sa production annuelle attendue, en particulier sur le P90 (production annuelle avec 90% d'être surpassée), le niveau dépassé neuf années sur dix.

Or les estimations faites avant construction se révèlent optimistes : aux États-Unis, les projets solaires produisent en moyenne nettement moins que prévu. Un P90 surestimé conduit à prêter trop.

Nous estimons un P90 à partir de la production réellement observée et vérifions s'il est bien calibré.

---

## 3. Le gabarit en six lignes

### 3.1. La décision

- **Qui décide quoi, avec la prédiction :** l'analyste project finance du prêteur fixe le montant de dette d'une centrale. Avec la prédiction, il garde le P90 du rapport de production, l'abaisse, ou réduit la dette.
- **Ce que coûte une erreur :** un P90 surestimé fait prêter trop, et la centrale risque de ne pas couvrir sa dette lors d'une mauvaise année. Un P90 sous-estimé fait prêter trop peu : le projet perd en rentabilité ou part chez un autre prêteur.

### 3.2. La cible

- **Ce qu'on prédit :** le facteur de charge annuel net de la centrale i l'année t = production nette (EIA-923) ÷ (puissance AC (EIA-860) × 8 760 h), et son P90.
- **À quel horizon :** chaque année d'exploitation complète après la mise en service.
- **Connu quand :** à la publication des données annuelles définitives de l'EIA, l'année suivante. La prédiction est faite à la date de financement, avant que la centrale produise.
- **Ce que la cible ne capture pas :** le revenu en dollars (qui dépend du prix de l'électricité) et la cause d'une sous-performance (météo, panne, écrêtement réseau).

### 3.3. La métrique

- **Celle qui mesure la décision (métier, lue par le comité de crédit) :** la part des centrales-années sous le P90 prédit (cible : 10 %), traduite en écart de dette en $/MW face au P90 de référence PVWatts.
- **Métrique modèle (lue par l'équipe data, sur la validation) :** pinball loss au quantile 0,10. Pas le R² seul.
- **Seuil d'utilité :** le modèle est utile si sa couverture reste entre 8 et 12 % et si sa pinball loss bat la baseline naïve. Sinon, on garde le P90 du rapport.

### 3.4. Les garde-fous

- **Variables interdites :** la production passée de la centrale évaluée ; l'ensoleillement réel de l'année prédite (inconnu au moment du financement). On utilise seulement l'ensoleillement moyen de long terme.
- **Personnes protégées :** aucune. Les données portent sur des centrales, pas sur des personnes physiques : le cas n'entre pas dans l'annexe III de l'AI Act. Un analyste nommé signe quand même le montant ; le modèle ne décide jamais seul.
- **Fuites :** découpage par centrale (jamais la même centrale en apprentissage et en test), années de test postérieures aux années d'apprentissage, et chaque variable doit être connue à la date de financement (jointure à date de validité).
- **Quand on arrête :** si la couverture sort de 7 à 13 %, ou si le modèle fait moins bien que la référence PVWatts.

### 3.5. Les données

- **Sources :** EIA-923 (production réelle par centrale) ; EIA-860 (puissance, localisation, technologie fixe ou trackers, date de mise en service) ; PUDL / Catalyst Cooperative (données EIA nettoyées et jointes) ; NSRDB / NREL (ensoleillement par site) ; PVWatts / SAM (production attendue avant construction, référence) ; Berkeley Lab « Utility-Scale Solar » (contrôle des facteurs de charge).
- **Licence :** EIA, NSRDB et PVWatts sont des données publiques du gouvernement américain ; PUDL et Berkeley Lab sont sous Creative Commons Attribution.
- **Période :** centrales PV de plus de 5 MWac, années civiles complètes jusqu'à la dernière année définitive publiée.
- **Ce qui manque :** les vrais P90 bancaires d'avant construction (non publics, approchés par PVWatts), les causes des arrêts (pannes, écrêtement réseau) et les prix de vente de l'électricité.

### 3.6. Le plan

- **Naïf :** facteur de charge moyen par État.
- **Meilleur :** OLS, avec un P90 tiré du quantile des résidus, et test de calibration.
- **Lourd :** gradient boosting avec perte quantile, comparé à l'OLS.
- **Les jalons :** 
  - **Jalon 1 :** cadrage, rendu avant le 14/12 pour le bonus (date limite 16/12, 23 h 59).
  - **Jalon 2 :** OLS et calibration, le 29/01.
  - **Février :** modèle champion, traduction en $/MW, interface (localisation, puissance, technologie) et soutenance.
- **Qui fait quoi :** trois rôles qui tournent à chaque jalon. Données : [Prénom] ; Modèle : Isabella ; Revue : Lukas.

---

## 4. Qui nous sommes

### 4.1. La persona d'équipe

Nous sommes l'équipe data d'une banque qui finance des centrales solaires aux États-Unis. Avant chaque financement, nous vérifions si le P90 annoncé dans le rapport de production est crédible, et combien de dette il permet de porter.

### 4.2. Les personnes individuelles

- **Analyste project finance - Lukas :** porte la décision et la métrique métier ; traduit le P90 en dette ($/MW), fixe le seuil d'utilité, présente le résultat comme devant le comité de crédit.
- **Data engineer énergie - Ignacio :** porte les données ; EIA-923, EIA-860, NSRDB et PVWatts, jointure à date de validité, carte des fuites, coupe figée, notions techniques (trackers, ensoleillement).
- **Data scientist risque - Isabella Ferreira :** porte le modèle et sa validation ; OLS, P90, calibration, gradient boosting quantile, garde-fous, DECISIONS.md.

### 4.3. Les vraies personnes

**AZEVEDO FERREIRA Isabella**

- **Parcours :** Finance d’entreprise
- **Métier visé :** Manager dans un cabinet de conseil, puis de la FP&A au sein d'une grande entreprise.
- **Pourquoi ce track :** La meilleure façon de prendre des décisions financières et stratégiques est de s'appuyer sur des données fiables et des modèles de prévision adaptés.
- **Centres d'intérêt :** Art, literature, cyclisme, crochet et musculation.

**SAN MARTIN Lukas**

- **Parcours :** Finance d’entreprise
- **Métier visé :** Cabinet de conseil, PMO.
- **Pourquoi ce track :** Je m'intéresse à l'analyse technico-économique et à l'analyse de données pour la prise de décision dans le cadre de la transition énergétique. 
- **Centres d'intérêt :** Énergies et décarbonation.

**ROCO Ignacio**

- **Parcours :** Finance d’entreprise
- **Métier visé :** PMO, Supply Chain, ESG
- **Pourquoi ce track :** Parce que c'etait la route plus logique à suivre selon mes parcours
- **Centres d'intérêt :** Football, Running, Lecture
