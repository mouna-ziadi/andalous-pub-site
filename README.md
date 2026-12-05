# Andalous Pub | أندلس بوب — Site vitrine bilingue (AR / FR)

Site web **statique** et **responsive** pour l'atelier de calligraphie arabe **Andalous Pub**
(propriétaire : **Taher Shabou** — Soliman 8020, gouvernorat de Nabeul, Tunisie).
Généré avec **Python**, sans base de données ni paiement : c'est une vitrine publicitaire.
Les clients contactent l'atelier directement par **WhatsApp** (+216 55 152 428).

## Fonctionnalités
- Interface en **arabe (RTL)** par défaut + bouton **AR / FR** pour passer au français (choix mémorisé)
- Affiche d'accueil, palette or / bleu nuit / crème inspirée de l'affiche de la boutique
- Liste déroulante **« الخدمات / Services »** : filtre les produits par type (tous les produits par défaut)
- **Pagination** de la liste de produits (6 par page)
- Bouton **« تواصل معنا الآن »** sous chaque produit (message WhatsApp pré-rempli)
- Section adresse avec carte Google Maps, pied de page avec logo, présentation et réseaux sociaux
- Déploiement automatique sur **GitHub Pages** (GitHub Actions)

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

## Déployer gratuitement sur GitHub Pages (HTTPS)
1. Créez un dépôt GitHub **public**, puis :
   ```bash
   git init && git add . && git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/VOTRE-COMPTE/andalous-pub-site.git
   git push -u origin main
   ```
2. **Settings → Pages → Source : GitHub Actions**.
3. À chaque `git push`, le workflow exécute `python build_site.py` et publie le dossier `site/`.

## Nom de domaine
Un nom de domaine ne peut pas contenir d'espaces : « Andalous Pub Soliman » devient par exemple
`andalous-pub-soliman.is-a.dev` (sous-domaine gratuit, à demander par Pull Request sur
`github.com/is-a-dev/register` avec un fichier `domains/andalous-pub-soliman.json`
dont le `CNAME` pointe vers `VOTRE-COMPTE.github.io`). Ensuite : **Settings → Pages → Custom domain**,
puis cochez **Enforce HTTPS**.

## Images — droits d'utilisation
Vérifiez que vous avez le droit d'utiliser chaque image (surtout avant une vente du site).
Plusieurs images de calligraphie fournies portent un filigrane d'un autre site : remplacez-les
par les créations de l'atelier avant la mise en production.
