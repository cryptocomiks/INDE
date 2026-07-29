# Plan SNKRS — 60 000 abonnés, 5 000 actifs/jour

Calibré sur les fiches publiques vérifiées des deux produits de référence
(`/startup/{slug}.md`, revenus certifiés par API de paiement).

**Ton actif, ce n'est pas 60 000 abonnés. C'est 5 000 actifs par jour.**
Quelqu'un qui ouvre un canal de drops tous les jours n'est pas un spectateur :
c'est un acheteur, souvent un revendeur. C'est la population la plus chère à
acquérir de tout l'e-commerce, et tu l'as déjà.

---

## 1. Correction : j'avais sous-évalué le prix d'un facteur 4 à 7

Dans la note précédente je raisonnais à 10 €/mois. Les prix réels du marché :

| Produit | Grille tarifaire | ARPU réel |
|---|---|---:|
| Akari Tickets (alertes) | 9,99 £ / **65 £** / 200 £ par mois | **77 $** |
| ControlResell (tracker) | 19,99 € / 29,99 € / 59,99 € / 119,99 € | **42 $** |

Personne dans cette niche ne vend à 10 €. **Le palier d'entrée est à 20 €, le
palier principal à 30–65 €.** Logique : ces gens gagnent de l'argent avec l'outil,
donc ils raisonnent en retour sur investissement, pas en dépense.

Toute la suite est recalculée sur cette base.

---

## 2. Le fait le plus important : les deux modèles vont en sens inverse

Les deux font ~15–17 k$ de MRR **aujourd'hui**. Leur trajectoire sur 12 mois n'a
rien à voir.

| | Akari — **alertes** | ControlResell — **outil** |
|---|---:|---:|
| Août 2025 | 52 572 $ | 1 571 $ |
| Juillet 2026 | 16 490 $ | 17 336 $ |
| **Variation 12 mois** | **−69 %** | **+1 004 %** |
| Croissance 30 j | −13,8 % | **+36,8 %** |
| Abonnés actifs | 225 | 349 |
| ARPU | 77 $ | 42 $ |

**Akari perd 69 % de son chiffre en un an. ControlResell fait ×11.**

C'est la thèse « les alertes recrutent, l'outil retient » — sauf que ce n'est plus
une intuition, c'est mesuré. Un abonnement d'alertes, on le résilie le mois où on
n'achète pas. Un outil où sont douze mois de comptabilité, on ne le résilie
jamais.

> ⚠️ Lecture honnête : Akari est **un seul** business, et la baisse pourrait
> tenir à son marché (billetterie) plutôt qu'au modèle. Mais la décroissance est
> **monotone sur douze mois consécutifs** — c'est plus cohérent avec de l'érosion
> qu'avec de la saisonnalité.

**Conséquence directe : le paywall alertes reste ta première étape, mais ce n'est
pas ta destination.** Tu le lances pour encaisser vite et prouver que ton audience
paie. L'actif, c'est l'outil.

---

## 3. Tu as déjà plus de distribution que le leader français

ControlResell, c'est ton modèle presque exact — et le détail qui compte :

- **Créé en janvier 2025**, donc 18 mois pour arriver à 15 k$/mo
- Son fondateur a **444 abonnés sur X**
- Domain rating 19 → **ce n'est pas du SEO**, la croissance vient d'une chaîne
  YouTube et d'un podcast
- Cible : *« revendeurs sur Vinted, Shopify, eBay »* — adjacent au tien, **pas
  spécifiquement sneakers**
- Sa propre fiche dit : *« image de marque reconnue dans le secteur (France
  uniquement). Le potentiel est énorme, surtout aux US. »*

**Il a mis 18 mois à construire une distribution que tu as déjà.** 444 abonnés X
contre tes 60 000, et 5 000 personnes actives quotidiennement.

La partie que la majorité rate — la distribution — est la seule que tu as déjà
faite. Ce qui te reste, c'est la partie qui s'exécute.

---

## 4. Combien tu peux faire, concrètement

Les deux produits convertissent **29,6 %** de leurs utilisateurs en abonnés
payants (225/761 et 349/1 177 — deux chiffres quasi identiques).

> ⚠️ Le nombre d'abonnés est vérifié par API de paiement ; le nombre
> d'utilisateurs est une **estimation** TrustMRR. Prends ces 29,6 % comme un ordre
> de grandeur, pas comme une constante.

Sur tes 5 000 actifs quotidiens :

| Taux de conversion | Abonnés | à 15 €/mo | à 25 €/mo | à 40 €/mo |
|---:|---:|---:|---:|---:|
| 2 % | 100 | 1 500 € | 2 500 € | 4 000 € |
| **3 %** | **150** | 2 250 € | **3 750 €** | 6 000 € |
| **5 %** | **250** | 3 750 € | **6 250 €** | 10 000 € |
| 7 % | 350 | 5 250 € | 8 750 € | 14 000 € |

**Repère : ControlResell fait 14 776 $ avec 349 abonnés.** La ligne « 7 % » de ce
tableau, c'est exactement son échelle actuelle — atteignable pour toi puisque
c'est 350 personnes sur 5 000, pas sur 60 000.

Fourchette réaliste **6 à 12 mois : 3 000 à 8 000 €/mois.** Pas 500 €, pas
50 000 €.

---

## 5. Le plan

### Semaines 1–2 — Le paywall, sur Whop, sans écrire une ligne de code

**Akari tourne sur Whop.** Pas de plateforme maison, pas de dev. Tu peux être en
production ce week-end.

| Palier | Contenu | Prix |
|---|---|---|
| Gratuit | Alerte à J+0, tout le monde | 0 € |
| **Premium** | **Filtre par pointure** (l'irritant n°1), filtres marque/région, notification directe, historique restocks | **24,99 €/mo** |
| Pro | + accès API, alertes illimitées, support prioritaire | 49,99 €/mo |

Ne descends pas sous 20 €. Akari vend son palier principal 65 £ ; en te plaçant à
25 € tu es déjà l'option accessible du marché.

> Pour le **test** des sept premiers jours, n'ouvre que le palier à 24,99 € : deux
> paliers donnent deux signaux flous au lieu d'un signal net. Le palier Pro
> s'ajoute une fois le taux connu. Détail dans [LANCEMENT-TEST.md](LANCEMENT-TEST.md).

**Objectif de cette étape : mesurer ton vrai taux de conversion.** Pas maximiser
le revenu. Tu remplaces la colonne du tableau ci-dessus par ton chiffre réel, et
tout le reste du plan devient calculable.

### Semaine 2 — Logger l'historique des prix

Gratuit maintenant, irrécupérable plus tard. Même si tu n'exploites ces données
que dans six mois.

### Mois 2–4 — Le tracker de revente

Le produit qui ne décroît pas. Stack de ControlResell, si ça aide : React Native
+ Kotlin + React, MySQL, Stripe. Marge nette 70 %.

Grille calée sur la sienne, à ±0 : 19,99 € / 29,99 € / 59,99 €. Tu le vends
d'abord aux abonnés premium de l'étape 1 — ils t'ont déjà donné leur carte.

Ton angle différenciant : **ControlResell vise Vinted et eBay, pas les sneakers.**
Tailles, StockX/Vinted/Wethenew, cote par modèle, marge nette après frais de
plateforme et d'envoi — c'est un produit spécifique, pas un clone.

### Mois 4+ — Selon ce que les données disent

La couche B2B (vendre le flux restock) si des pros te sollicitent, l'analytics
« quelle paire acheter » si ton historique est assez fourni.

---

## 6. Ce que je ferais aussi cette semaine, en parallèle

**Contacter ControlResell pour un deal d'affiliation.** Ils sont français,
au-dessus de leur fiche il est écrit noir sur blanc qu'ils cherchent à grandir,
et tu as l'audience qu'ils n'ont pas.

Revenu possible en quelques semaines, zéro développement. Et surtout : **ça te
donne le vrai taux de conversion de ton audience sur un outil payant, avant
d'investir des mois à en construire un.** Si ton audience convertit bien chez eux,
tu sais que ton produit marchera. Si elle ne convertit pas, tu viens d'économiser
trois mois.

Ce n'est pas un business — c'est le test le moins cher que tu puisses faire.

---

## 7. Le sponsoring, maintenant que je connais tes chiffres

6 000 vues par story sur 60 000 abonnés, c'est **10 % de reach** — c'est bon pour
Instagram. Combiné à 5 000 actifs quotidiens et à ta preuve sociale, c'est un
inventaire publicitaire réel et vendable dès aujourd'hui.

Mais ça reste non récurrent, plafonné, à renégocier chaque mois, et chaque
placement grignote la confiance qui fait toute la valeur du canal.

**Traite-le comme ce qu'il est : de quoi financer les mois 2 à 4 pendant que tu
construis le tracker.** Pas comme une destination.

---

## Ce qui rend ta situation inhabituelle

La séquence complète ci-dessus ne demande **aucune acquisition payante**. Tu ne
paies jamais pour un utilisateur.

ControlResell a mis 18 mois à se construire un canal, avec 444 abonnés X au
départ, et vaut aujourd'hui environ **370 K$** au multiple médian du marché
(2,13× le CA annuel, marge 88 %).

Tu démarres avec le canal déjà en place.

---

## Limites

- Les 29,6 % de conversion viennent de **deux** entreprises, et reposent sur une
  estimation d'utilisateurs, pas sur un chiffre vérifié.
- Le lien entre « actifs quotidiens sur le canal » et « utilisateurs inscrits »
  n'est mesuré nulle part ici. C'est l'inconnue principale du tableau §4, et c'est
  exactement ce que l'étape 1 sert à lever.
- La chute d'Akari est un signal fort, pas une loi : un seul business observé.
- Les montants sont en dollars quand ils viennent de TrustMRR, en euros quand ce
  sont des recommandations de prix. Au taux actuel l'écart est faible mais réel.
