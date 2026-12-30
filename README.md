# HomeSoon — site vitrine

Page de présentation de HomeSoon (`index.html`) et infos légales (`legal.html`).
Site statique servi par GitHub Pages depuis la branche `main`, à `https://homesoon-app.github.io/` (l'app est dans le dépôt `app`, à `/app/` : ne pas créer de dossier `app/` ici).
`.well-known/assetlinks.json` prouve à Google que l'app Android et le site vont ensemble (généré par `tools/android.py` dans le dépôt `app`) ; `.nojekyll` est indispensable pour qu'il soit publié. Les captures (`img/`) viennent de données d’exemple, jamais de vraies données.

## Langues
- Français : `index.html`, `legal.html` (version de référence)
- Anglais : `en/index.html`, `en/legal.html`
- Néerlandais : `nl/index.html`, `nl/legal.html`

Les trois versions partagent `img/` et le guide PDF (en français). Quand un texte change en français, mettre aussi à jour `en/` et `nl/`. Le sélecteur FR · EN · NL est dans l’en-tête de chaque page.

## Guide d’utilisation (PDF)
- Sources : `guide/fr.md`, `guide/en.md`, `guide/nl.md` (Markdown), mise en page `guide/guide.css`, captures `guide/img/` (données d’exemple).
- Construire les 3 PDF : `python3 guide/build.py` (pandoc + Playwright ; `PW_CHROME=/chemin/vers/chromium` si besoin).
- Résultat : `HomeSoon-guide-utilisation.pdf` (FR), `HomeSoon-user-guide.pdf` (EN), `HomeSoon-handleiding.pdf` (NL).
- Quand une fonction change dans l’app, mettre à jour les trois `.md`, puis reconstruire.

## Captures
`python3 guide/captures.py /chemin/vers/app` refait toutes les captures du site et du guide avec des données d’exemple (ajouter un nom, par exemple `tel_semaine`, pour n’en refaire qu’une partie). Vérifier ensuite que les légendes et les textes `alt` disent toujours ce qu’on voit.
