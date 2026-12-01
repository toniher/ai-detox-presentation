# AI Detox

~10 min talk for the CRG community: dealing with AI at work (and beyond) in a healthier way.

## Structure
- `docs/index.md`: title slide, includes each section
- `docs/_sections/`: `intro`, `addiction`, `ownership`, `detox`, `closing`, `references`
- `docs/_sass/custom.scss`: theme

## Build
```sh
python -m venv .venv && . .venv/bin/activate
pip install -r docs/requirements.txt
cd docs && make revealjs   # output in docs/_build/revealjs
```
Press `S` in the slides for speaker notes. Automatic deploys to GitHub Pages are disabled for now; run the "Deploy slides to Pages" workflow by hand from the Actions tab.

## Export to PDF
Uses reveal.js's built-in print mode, in a Chromium-based browser (Chrome, Chromium, Edge).

1. Build the slides (see above) and serve them:
   ```sh
   python -m http.server 8000 -d docs/_build/revealjs
   ```
2. Open <http://localhost:8000/index.html?print-pdf> (the `?print-pdf` part matters).
3. Print (`Ctrl+P`) and set:
   - Destination: **Save as PDF**
   - Layout: **Landscape**
   - Margins: **None**
   - **Background graphics**: on (otherwise the dark divider slides and the grid paper come out white)
4. Save. Expect one page per slide (20 slides).

Speaker notes are not included in the PDF.
