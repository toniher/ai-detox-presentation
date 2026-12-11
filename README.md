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
The "Deploy slides to Pages" workflow runs automatically on pushes to `main` that change `docs/` (or the workflow file); you can also start it by hand from the Actions tab.

## Speaker notes
Most slides carry speaker notes with extra context, sources and prompts for the room:

- Written in `docs/_sections/*.md` as `{revealjs-notes}` code fences (MyST syntax). A fence belongs to the slide it appears in (the one under the nearest heading above it), so put it after the slide's content, before the next heading.
- The `RevealNotes` plugin is enabled in `docs/conf.py`, so notes survive the build into `docs/_build/revealjs`.
- To use them while presenting, open the built slides and press `S`. reveal.js opens a presenter view in a separate window with the current and next slide, your notes and a timer. The audience only sees the main window.
- Notes never render on the projected slide and are left out of the PDF export.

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
