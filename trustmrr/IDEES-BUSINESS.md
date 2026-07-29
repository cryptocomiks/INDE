# Idées business classées par vitesse de rentabilité

Tu as raison sur le diagnostic : la majorité échoue sur la distribution, pas sur
le produit. Ça change le critère de classement. **On ne classe pas par taille de
marché, on classe par « combien de ton canal SNKRS l'idée consomme ».**

Une idée à 50 000 $/mois qui demande de l'acquisition à froid est plus lente
qu'une idée à 5 000 $/mois branchée sur une audience déjà chaude.

Toutes les preuves ci-dessous viennent de produits réels avec **revenus vérifiés
par API de paiement**, pas de déclaratif. La colonne « rampe » est le CA cumulé
divisé par le MRR actuel : le nombre de mois qu'il a fallu au produit pour
atteindre son niveau.

---

## Vue d'ensemble

| # | Idée | 1er € | Effort | Preuve (MRR) | Rampe | Plafond réaliste |
|---|---|---|---|---|---|---|
| **1** | **Paywall sur les alertes** | **jours** | très faible | Akari Tickets 17 000 $ | 50 mo | 5–17 k$/mo |
| **2** | **Tracker de revente (P&L)** | 4–8 sem. | moyen | ControlResell 15 000 $ | **6,1 mo** | 15 k$/mo |
| 3 | Sponsoring dans les alertes | jours | nul | — | — | non récurrent |
| 4 | API restock (B2B) | 6–10 sem. | moyen | GetXAPI 1 387 $ (+686 %/mo) | — | 10–30 k$/mo |
| 5 | Analytics « quelle paire acheter » | 8–12 sem. | élevé | Dropkiller 53 000 $ | 8 mo | 20–50 k$/mo |
| 6 | Racheter un produit existant | immédiat | capital | 20 annonces < 70 k$ | — | variable |
| 7 | Marchés de prédiction (Crypto) | 6–10 sem. | moyen | PolyPick 19 000 $ | **1,4 mo** | 11–19 k$/mo |

---

## Tier 1 — encaisser le canal que tu as déjà

### 1. Paywall sur les alertes SNKRS ⭐ commence par là

**C'est la seule idée où tu n'as rien à construire.** Tu as le produit et
l'audience ; il manque un bouton.

Structure qui marche dans cette niche :

| Palier | Contenu | Prix indicatif |
|---|---|---|
| Gratuit | Alerte à J+0, tous produits | 0 € |
| Payant | Alerte **anticipée**, filtres pointure/marque/région, webhook, historique des restocks, notifs illimitées | 8–15 €/mo |

**Preuve : Akari Tickets, 17 000 $/mois, 855 K$ cumulés.** Groupe d'alertes temps
réel sur des stocks limités — billets de concert au lieu de sneakers. Modèle
identique au tien. Ils facturent, tu ne factures pas.

- **1er € : quelques jours.** Stripe + un rôle premium.
- **Le vrai risque : ton palier gratuit est déjà trop bon.** Si les gens ont déjà
  tout, il n'y a rien à vendre. Le levier le plus propre est **l'avance en
  temps** — 30 à 120 secondes suffisent dans cette niche, et ça ne dégrade pas le
  gratuit.
- **Le plafond est ton audience.** C'est le point faible : cette idée ne grandit
  pas toute seule. D'où l'idée 2.

### 2. Le tracker de revente — la vraie machine récurrente

**Preuve : ControlResell, 15 000 $/mois — atteints en 6,1 mois.** Description :
*« logiciel en abonnement mensuel qui permet aux revendeurs de suivre toutes
leurs ventes et leurs achats »*.

Un tableau de bord de compta pour revendeur : achats, ventes, frais de plateforme
et d'envoi, marge nette par paire, valeur et rotation du stock, export fiscal.

Pourquoi c'est mieux que les alertes malgré le développement à faire :

- **Ça retient.** On ne quitte pas l'outil où sont trois ans de comptabilité. Une
  alerte, on s'en désabonne le mois où on n'achète rien.
- **Ça se vend plus cher** — 20–30 €/mois se justifient sur un outil de gestion.
- **Ça ne dépend plus de ton audience.** Le bouche-à-oreille entre revendeurs
  prend le relais, et l'outil se référence tout seul.

**L'enchaînement optimal : les alertes recrutent, le tracker retient.** Les deux
se vendent aux mêmes personnes, et l'idée 1 finance l'idée 2.

### 3. Sponsoring dans les alertes — utile, mais ce n'est pas un business

Revenu dès la première semaine, zéro développement. Mais : non récurrent,
plafonné par ton audience, renégocié chaque mois, et chaque placement grignote la
confiance qui fait la valeur du canal.

**À traiter comme un financement de pont pour payer le développement de l'idée 2,
pas comme une destination.**

---

## Tier 2 — construire par-dessus le canal

### 4. Vendre la donnée, pas l'alerte (B2B)

Tu produis déjà un flux de données restock. Les consommateurs paient 10 €/mois ;
les autres bots, apps et revendeurs pros paieraient bien plus pour le flux brut.

Deux preuves de ce que vaut la couche infra dans cette niche :

- **STELLA PROXIES** : proxies *« optimisés pour les sneakers et les sorties
  limitées »*, **40 000+ clients, 4,2 M$ cumulés**. Le budget outillage existe
  massivement chez les revendeurs.
- **GetXAPI** : *« l'API Twitter la moins chère, 0,001 $ l'appel »* — 1 387 $ de
  MRR, **+686 % en 30 jours**. Vendre un accès API bon marché à une donnée que
  les autres galèrent à obtenir, ça décolle vite.

⚠️ **Le piège Stella à voir** : 4,2 M$ cumulés mais seulement **636 $ de MRR**.
C'est du transactionnel au volume, pas de l'abonnement. Si tu fais cette idée,
fais-la en abonnement par palier d'appels — sinon tu construis du chiffre
d'affaires sans construire d'actif.

### 5. L'analytics « quelle paire acheter »

**Preuve : Dropkiller, 53 000 $/mois** — *« service en abonnement donnant aux
e-commerçants l'accès à des insights produits »*. Le MRR le plus élevé de toutes
les idées de cette liste.

Version sneakers : spread revente/retail par modèle, prime historique, courbe de
décote après le drop, taux de sell-through, alerte sous-cotation. Tu passes de
« il y a un drop » à « ce drop est rentable, celui-là non ».

C'est le plus haut plafond de la liste et le plus gros chantier : il te faut un
historique de prix, donc **commence à logger dès maintenant, même si tu ne
construis ce produit que dans six mois.** La donnée d'historique ne se rattrape
pas rétroactivement.

---

## Tier 3 — options à considérer, pas à prioriser

### 6. Racheter plutôt que construire

Le chemin le plus rapide vers un produit *qui fonctionne déjà* : 20 annonces sous
70 K$ aujourd'hui, marge médiane 88 %.

Mais **aucune ne colle à la niche sneakers** — les moins chères sont des apps de
suivi de sevrage, de tutorat linguistique, de marketing Reddit. Racheter n'a de
sens que si tu trouves un produit que ton audience veut *déjà*. Sinon tu rachètes
un produit sans distribution, c'est-à-dire exactement le problème que tu essaies
d'éviter.

### 7. Marchés de prédiction — pour Crypto Comics, plus tard

**PolyPick : 19 000 $ de MRR pour seulement 27 000 $ de CA cumulé — 1,4 mois de
rampe, la plus rapide des 510 startups analysées.** Et il est en vente.

Le signal est excellent, mais c'est ton autre audience, plus petite, et ça ajoute
un sujet réglementaire (l'ANJ est stricte en France sur ce qui touche au pari —
un outil d'analyse n'est pas un opérateur de jeu, mais la frontière dépend de la
présentation et de la monétisation).

**Le bon moment, c'est après l'idée 2 :** le moteur d'alertes temps réel que tu
auras écrit pour SNKRS se redéploie sur Polymarket sans le réécrire.

---

## À ne pas faire

| Idée | Pourquoi non |
|---|---|
| Newsletter payante | 97 $ de MRR médian sur 47 concurrents. La meilleure de tout le site plafonne à 9 200 $ — et elle est en vente. |
| Communauté payante | 2 550 $ de MRR médian. |
| Média / contenu crypto | 915 $ de MRR médian. Le n°1 de la catégorie est une API de formulaire de contact, pas un produit crypto. |
| Revente de proxies | 40 000 clients chez le leader, capital et infra lourds, et du transactionnel : 636 $ de MRR pour 4,2 M$ de CA. |

---

## Calibrer sur ton audience

Je ne connais pas la taille de ton compte SNKRS, et c'est **la variable qui décide
si l'idée 1 suffit ou si elle n'est qu'un tremplin vers l'idée 2.**

Ordres de grandeur pour un abonnement à 10 €/mois :

| Audience | à 1 % converti | à 3 % converti |
|---:|---:|---:|
| 10 000 | 1 000 €/mo | 3 000 €/mo |
| 50 000 | 5 000 €/mo | 15 000 €/mo |
| 100 000 | 10 000 €/mo | 30 000 €/mo |

⚠️ **Ces taux de 1–3 % sont une hypothèse de planification, pas une donnée
TrustMRR.** TrustMRR vérifie les revenus, pas les taux de conversion. Prends-les
comme une fourchette pour te situer, à remplacer par tes vrais chiffres dès le
premier mois de paywall.

Lecture : **en dessous de ~30 000 abonnés, l'idée 1 seule ne fait pas un revenu
sérieux** — elle sert alors à valider que ton audience paie, puis à financer
l'idée 2. Au-dessus, elle peut suffire à vivre pendant que tu construis la suite.

---

## Le plan que je suivrais

1. **Semaine 1–2** — Paywall sur les alertes. Avance en temps + filtres. Objectif
   : mesurer ton vrai taux de conversion, pas maximiser le revenu.
2. **Semaine 2** — Commencer à logger l'historique des prix, même sans produit
   pour l'exploiter. C'est gratuit maintenant et irrécupérable plus tard.
3. **Mois 2–3** — Le tracker de revente, vendu aux abonnés payants de l'étape 1.
   C'est le produit qui tient dans la durée.
4. **Mois 4–6** — Selon ce que les données montrent : la couche B2B (idée 4) si
   des pros te sollicitent, l'analytics (idée 5) si ton historique est assez
   riche.
5. **Ensuite** — Redéployer le moteur d'alertes sur les marchés de prédiction
   pour Crypto Comics.

Sur toute cette séquence, tu n'achètes jamais un seul utilisateur. C'est le point.

---

## Limites

- Les montants cités sont des **plafonds prouvés par d'autres équipes**, pas des
  projections sur tes comptes. Rien ici ne dit comment ton audience convertit.
- La rampe (CA cumulé ÷ MRR) suppose un MRR à peu près stable dans le temps. Elle
  surestime la vitesse d'un produit qui aurait chuté puis rebondi.
- Les délais « 1er € » supposent que tu développes toi-même et que le canal SNKRS
  est actif et engagé.
- Le point réglementaire de l'idée 7 est un signalement, pas un avis juridique.
