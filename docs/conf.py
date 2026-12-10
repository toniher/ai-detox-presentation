# Configuration file for the Sphinx documentation builder.
# Adapted from biocorecrg/elixir-intro-esquemas.

project = "AI Detox"
author = "Toni Hermoso Pulido"
language = "en"

extensions = [
    "sphinx.ext.githubpages",
    "myst_parser",
    "sphinx_revealjs",
    "sphinx_revealjs.ext.footnotes",
    "sphinx_revealjs.ext.sass",
    "sphinx_bioschemas",
]

source_suffix = [".rst", ".md"]
templates_path = ["_templates"]
exclude_patterns = ["_build", "_sections", "Thumbs.db", ".DS_Store"]

# -- Reveal.js output ---------------------------------------------------------
revealjs_html_theme = "revealjs-simple"
revealjs_static_path = ["_static"]
revealjs_style_theme = "custom.css"
revealjs_sass_src_dir = "_sass"
revealjs_sass_out_dir = "_static"
revealjs_sass_auto_targets = True
revealjs_script_conf = {
    "width": 1920,
    "height": 1080,
    "margin": 0.04,
    "minScale": 0.2,
    "maxScale": 2.0,
    "controls": True,
    "progress": True,
    "hash": True,
    "center": True,
    "transition": "slide",
}
revealjs_script_plugins = [
    {"name": "RevealNotes", "src": "revealjs/plugin/notes/notes.js"},
    {"name": "RevealHighlight", "src": "revealjs/plugin/highlight/highlight.js"},
]

# -- HTML output --------------------------------------------------------------
html_theme = "furo"
html_favicon = "_static/favicon.ico"  # CRG favicon, from crg.eu
html_static_path = ["_static"]

myst_enable_extensions = [
    "colon_fence",
    "html_admonition",
    "html_image",
    "linkify",
    "substitution",
    "tasklist",
]
suppress_warnings = ["myst.header"]

# -- Bioschemas (JSON-LD in every page head) ----------------------------------
bioschemas = ["bioschemas.yaml"]
bioschemas_validate = "strict"
bioschemas_validate_recommended = "info"
bioschemas_validate_fetch = True  # download profile spec from BioSchemas GitHub, cached after first fetch
