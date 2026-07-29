# Le test à lancer ce week-end

## L'entreprise

**SNKRS Premium** — un palier payant sur le canal d'alertes que tu diffuses déjà.

Modèle exact d'Akari Tickets (17 366 $/mo, 225 abonnés, tourne sur Whop sans
plateforme maison). Tu as déjà le produit et l'audience. Il manque un bouton.

**Ce n'est pas encore l'entreprise finale** — le tracker de revente l'est. Mais
c'est le seul test qui te dit, en sept jours et pour zéro euro de développement,
si tes 5 000 actifs quotidiens sortent leur carte. Tout le reste du plan dépend de
cette réponse, donc c'est par là qu'on commence.

---

## Correction importante avant de monter quoi que ce soit

Je t'ai recommandé « l'avance en temps » comme levier premium. **Sur ta situation
précise, c'est le mauvais choix pour un v1.**

Pour donner 60 secondes d'avance au payant, tu as deux options : accélérer le
premium (c'est du développement, donc ce n'est plus un test rapide) ou **ralentir
le gratuit** — c'est-à-dire dégrader ce que 5 000 personnes ont déjà. Sur une
communauté active tous les jours et construite sur la confiance, tu prends le
retour de bâton et tu abîmes l'actif que tu essaies de monétiser.

**Règle du v1 : tu ajoutes, tu ne retires jamais.** Le canal gratuit reste
exactement ce qu'il est aujourd'hui. Le premium se justifie par ce qu'il ajoute.

---

## Ce que contient le Premium

Quatre choses, toutes livrables sans écrire de code :

| Fonction | Pourquoi ça vaut 25 € | Coût pour toi |
|---|---|---|
| **Filtre par pointure** | Il ne reçoit que les drops dans SA taille, en DM. Fini le scroll. | Config du bot |
| **Filtre marque / région** | Il ne suit que ce qu'il revend vraiment | Config du bot |
| **Notification directe** (DM/push) | Il n'a plus à ouvrir le canal — c'est le canal qui vient à lui | Config du bot |
| **Historique des restocks** | Quel modèle revient, à quelle fréquence, en quelle quantité | Un Google Sheet partagé suffit au départ |

Le filtre par pointure fait le gros du travail. C'est l'irritant n°1 d'un canal de
drops : 90 % de ce qui passe ne concerne pas la personne.

---

## Le prix

**Un seul palier. 24,99 €/mois. Pas de promo, pas de tarif fondateur.**

- Un seul palier parce que tu testes *s'ils paient*, pas *combien*. Deux paliers
  te donnent deux signaux flous au lieu d'un signal net.
- 24,99 € parce que le marché est à 20 € minimum (ControlResell) et 65 £ pour le
  palier principal d'Akari. À 25 € tu es l'option accessible, pas la moins chère.
- Pas de promo parce qu'**un tarif de lancement te dit ce qu'ils paient en
  promo, pas ce qu'ils paient.** Tu peux toujours baisser plus tard ; tu ne peux
  pas dé-remiser.

---

## Le montage — une demi-journée

1. **Whop**, un produit, un abonnement mensuel à 24,99 €. C'est ce qu'utilise
   Akari. Si ton canal est sur Discord ou Telegram, Whop gère le rôle payant et le
   retire à la résiliation tout seul.
   *(Canal sur Instagram uniquement : crée un Telegram premium et fais-y basculer
   les payants — c'est l'occasion de sortir d'une plateforme que tu ne contrôles
   pas.)*
2. **Un canal premium** à côté de l'actuel. Le gratuit ne bouge pas.
3. **Le formulaire de pointure** à l'inscription — c'est lui qui alimente le
   filtre.
4. **Une page de vente d'un écran** : ce que tu reçois, le prix, le bouton. Whop
   la génère. N'y passe pas plus d'une heure.

Pas de logo, pas de nom de domaine, pas d'app, pas de site. Si tu te retrouves à
choisir une palette de couleurs, tu n'es plus en train de tester.

---

## Le lancement — jour J

L'ordre compte :

1. **Story** : tu annonces que tu prépares une version filtrée par pointure.
   Question ouverte : « ça vous intéresse ? ». Tu récupères des réponses en DM.
2. **48 h plus tard**, message sur le canal : c'est ouvert, voilà le lien, voilà
   ce que ça fait. Tu précises explicitement que **le canal gratuit ne change
   pas** — ça coupe court à la seule objection qui compte.
3. **Ensuite, une story tous les deux jours** pendant une semaine. Pas plus. Si ça
   ne prend pas en une semaine sur 5 000 actifs/jour, ce n'est pas un problème de
   fréquence de rappel.

---

## Ce que tu mesures

Une seule métrique : **le nombre d'abonnés payants à J+7**, rapporté à tes 5 000
actifs quotidiens.

| Résultat à J+7 | Taux | Lecture | La suite |
|---|---:|---|---|
| **< 50** | < 1 % | Ton audience consomme, elle n'investit pas. Ce sont des passionnés, pas des revendeurs. | Arrête le premium. Va voir le sponsoring — 6 000 vues/story se vendent — et teste le tracker séparément avant de conclure. |
| **50–150** | 1–3 % | Ça marche. 1 250 à 3 750 €/mois. | Enchaîne sur le tracker. C'est le scénario attendu. |
| **> 150** | > 3 % | Très bon. Tu es sur la trajectoire de ControlResell (349 abonnés). | Accélère : monte le tracker tout de suite et embauche de l'aide dessus. |

**Le vrai livrable du test n'est pas l'argent, c'est le taux.** Une fois que tu
connais ton chiffre, tout le tableau de projection devient calculable et tu arrêtes
de décider à l'aveugle.

Note à J+30 aussi : **combien ont résilié.** C'est ce chiffre qui te dit si tu
suis la courbe d'Akari (−69 % sur 12 mois) ou une courbe saine. S'il churne fort
dès le premier mois, ça confirme qu'il faut aller vite sur le tracker.

---

## Ce que tu ne fais pas pendant ce test

- Pas de développement custom, pas d'app, pas d'API
- Pas de deuxième palier, pas d'annuel, pas de lifetime
- Pas de branding
- Pas de ralentissement du canal gratuit
- **Pas de tracker en parallèle** — tu le construis *après* avoir le taux, pas
  avant

---

## En parallèle, deux choses gratuites

1. **Logger les prix dès maintenant.** Modèle, date, prix retail, prix de revente
   observé. Un Google Sheet suffit. C'est le socle de l'analytics « quelle paire
   acheter » (Dropkiller, 53 000 $/mo), et c'est la seule donnée de tout ce plan
   qui ne se rattrape pas rétroactivement.
2. **Écrire à ControlResell** pour une affiliation. Français, 15 k$/mo, ils
   écrivent eux-mêmes chercher à grandir. Si ton audience convertit chez eux, tu
   sais que ton tracker marchera avant d'avoir écrit une ligne. Si elle ne
   convertit pas, tu viens d'économiser un trimestre.

Ces deux actions ne consomment pas ton canal — elles ne rentrent donc pas en
concurrence avec le test.

---

## Le calendrier

| Quand | Quoi |
|---|---|
| Samedi | Montage Whop + canal premium + page de vente |
| Dimanche | Story teasing |
| Mardi | Ouverture, message canal |
| Mardi → mardi | Rappels tous les deux jours |
| J+7 | **Tu lis ton taux et tu décides** |
| J+30 | Tu lis ton churn |

---

## La seule chose qui peut mal tourner

Le risque n'est pas que personne ne paie — même 1 % est une information qui vaut
le week-end.

Le risque, c'est que **tu passes trois semaines à peaufiner au lieu de sept jours
à mesurer.** Le montage doit tenir en une demi-journée. S'il déborde, c'est que tu
as ajouté quelque chose qui n'était pas dans cette liste.
