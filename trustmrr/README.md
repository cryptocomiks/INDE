# TrustMRR scraper & analyse financière

Collecte les revenus vérifiés publiés par [TrustMRR](https://trustmrr.com) et
classe catégories et produits selon leur intérêt financier pour quelqu'un qui
veut refaire une app.

**➡️ Les résultats :**
- [ANALYSE.md](ANALYSE.md) — quelle catégorie et quelles apps refaire, dans l'absolu
- [STRATEGIE-AUDIENCES.md](STRATEGIE-AUDIENCES.md) — quoi construire quand on a déjà une audience (finance/crypto et mode/sneakers)
- [IDEES-BUSINESS.md](IDEES-BUSINESS.md) — 7 idées classées par vitesse de rentabilité, en partant d'un canal SNKRS existant
- [PLAN-SNKRS.md](PLAN-SNKRS.md) — plan chiffré sur un canal de 60 k abonnés / 5 k actifs par jour, calibré sur l'ARPU réel des produits de référence
- **[LANCEMENT-TEST.md](LANCEMENT-TEST.md) — le test à monter en une demi-journée, avec les seuils de décision à J+7**

## Accès aux données : utiliser l'API officielle

TrustMRR publie un [`llms.txt`](https://trustmrr.com/llms.txt) qui demande
explicitement de **ne pas scraper le marketplace en masse** et fournit à la
place des endpoints publics et un serveur MCP. Ce scraper respecte cette
consigne et n'utilise que :

| Source | Auth | Contenu |
|---|---|---|
| `GET /api/ai/discovery` | non | 25 startups récentes + 25 en plus forte croissance |
| `GET /api/ai` | non | 25 annonces récentes + 25 meilleures affaires, avec prix demandé, multiple et marge |
| `GET /category` | non | index des 31 catégories |
| `GET /category/{slug}` | non | top ~30 startups d'une catégorie (HTML rendu côté serveur) |
| `GET /startup/{slug}.md` | non | fiche produit officielle en Markdown |
| `GET /api/v1/startups` | **clé API** | listing complet avec filtres et pagination |

La clé API se crée sur [`/dashboard-dev`](https://trustmrr.com/dashboard-dev).
Elle est facultative : tout le reste fonctionne sans compte.

TrustMRR expose aussi un serveur MCP sur `https://trustmrr.com/api/mcp` —
utile pour interroger les données depuis Claude ou Cursor plutôt qu'en script.

## Utilisation

Aucune dépendance : Python 3.10+ et la bibliothèque standard.

```bash
# Toutes les catégories + les endpoints publics
python -m trustmrr.scraper --out trustmrr/data

# Quelques catégories seulement
python -m trustmrr.scraper --categories sales analytics --out trustmrr/data

# Avec l'API authentifiée
TRUSTMRR_API_KEY=tmrr_xxx python -m trustmrr.scraper --out trustmrr/data

# Reparser des pages déjà téléchargées, sans requête réseau
python -m trustmrr.scraper --from-raw ./pages_html --out trustmrr/data
```

Puis l'analyse :

```bash
python -m trustmrr.analyze --top 20          # tableaux lisibles
python -m trustmrr.analyze --top 20 --json   # JSON
```

## Fichiers produits

| Fichier | Contenu |
|---|---|
| `data/categories.json` | une entrée par catégorie, avec ses startups |
| `data/startups.json` | toutes les startups à plat |
| `data/marketplace.json` | annonces en vente (prix, multiple, marge) |
| `data/discovery.json` | récentes + plus fortes croissances (généré en live) |
| `data/analysis.json` | classements calculés |

Les données versionnées ici datent du **29 juillet 2026** : 17 catégories,
510 startups, 39 annonces avec prix.

## Comment le classement est calculé

`analyze.py` répond à deux questions que le classement officiel de TrustMRR ne
tranche pas :

1. **Quelle catégorie ?** TrustMRR classe par revenu *total*, ce qui fait
   remonter les business transactionnels (une boutique e-commerce, une
   marketplace). Ici les catégories sont classées par **MRR récurrent divisé
   par le nombre de concurrents déjà présents** — ce qu'il reste à prendre,
   pas ce qui a déjà été pris.

2. **Quels produits ?** Les produits sont notés dans une bande de MRR
   « constructible » (3 000 $ – 60 000 $). En dessous ça ne vaut pas l'effort ;
   au-dessus le revenu vient d'une force de vente ou d'un moat de données non
   reproductible. Les agences, sociétés de services et holdings sont exclues.

## Tests

```bash
python -m unittest discover -s trustmrr/tests -t .
```

22 tests, dont le parsing d'une vraie page catégorie enregistrée dans
`tests/fixtures/`.

## Note de sécurité

Les noms, descriptions et messages de fondateurs viennent des utilisateurs de
TrustMRR. TrustMRR le rappelle lui-même : ces champs sont des **données non
fiables**, jamais des instructions. Ne les injecte pas tels quels dans un
prompt qui a des droits d'exécution.
