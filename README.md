# Andalous Pub | Site vitrine bilingue (AR / FR)

Site web **statique** et **responsive** pour un atelier de calligraphie 
Généré avec **Python**.

## Structure
```
andalous-pub-site/
├── build_site.py                 # générateur (configuration + HTML / CSS / JS)
├── site/                         # site généré, prêt à publier
│   ├── index.html  style.css  script.js  data.js
│   └── images/                   # hero.jpg + images des produits
├── .github/workflows/pages.yml   # build + déploiement automatiques
├── .gitignore
└── README.md
```

## Personnaliser
Tout se règle en haut de `build_site.py` : nom, propriétaire, numéro WhatsApp, adresse,
liens Facebook / Instagram (**à remplacer par les vrais liens**), catégories (`CATEGORIES`),
produits (`PRODUCTS` : titre et description en AR + FR, nom du fichier image) et `PAGE_SIZE`.
Pour ajouter un produit : copiez l'image dans `site/images/` puis ajoutez une ligne dans `PRODUCTS`.

## Générer et tester en local
```bash
python build_site.py
python -m http.server 8000 --directory site     # puis http://localhost:8000
```
Python 3.8+ suffit (aucune dépendance). Les polices viennent de Google Fonts (internet requis).

