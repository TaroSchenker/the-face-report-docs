"""Sphinx configuration for The Face Report Open-Source Python & Data Documentation."""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Ensure local sibling build sources are importable if not installed in site-packages
for candidate in (
    ROOT.parent / "face-proportions-stats" / "src",
    ROOT.parent / "mpl-face-proportions" / "src",
):
    if candidate.is_dir() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

project = "The Face Report Python & Data Docs"
author = "The Face Report"
copyright = "2026, The Face Report (Known by One, LLC)"
release = "1.1.0"
version = "1.1"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "sphinx_copybutton",
    "sphinx_design",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# Canonical base URL for SEO & clean sitemap/meta links
html_baseurl = "https://docs.thefacereport.com/"
html_title = "The Face Report Docs"
html_short_title = "TFR Docs"
html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_extra_path = ["_extra"]

html_theme_options = {
    "logo": {
        "text": "The Face Report Docs",
    },
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "header_links_before_dropdown": 5,
    "show_nav_level": 2,
    "navigation_depth": 3,
    "show_toc_level": 2,
    "icon_links": [
        {
            "name": "face-proportions-stats on GitHub",
            "url": "https://github.com/TaroSchenker/face-proportions-stats",
            "icon": "fa-brands fa-github",
            "type": "fontawesome",
        },
        {
            "name": "mpl-face-proportions on GitHub",
            "url": "https://github.com/TaroSchenker/mpl-face-proportions",
            "icon": "fa-solid fa-chart-area",
            "type": "fontawesome",
        },
        {
            "name": "The Face Report Website",
            "url": "https://thefacereport.com/",
            "icon": "fa-solid fa-globe",
            "type": "fontawesome",
        },
    ],
    "external_links": [
        {"name": "Developer API", "url": "https://thefacereport.com/developers"},
        {"name": "The Face Report", "url": "https://thefacereport.com/"},
    ],
    "footer_start": ["copyright", "sphinx-version"],
    "footer_end": ["theme-version"],
    "secondary_sidebar_items": ["page-toc", "sourcelink"],
}

html_context = {
    "default_mode": "light",
}

html_meta = {
    "robots": "index, follow",
    "description": (
        "Official Sphinx documentation for face-proportions-stats (Apache Arrow/Parquet "
        "CC-BY 4.0 dataset & geometric ratio library) and mpl-face-proportions "
        "(Matplotlib anthropometric visualization toolkit) by The Face Report."
    ),
}

# Napoleon & autodoc settings
napoleon_google_docstring = False
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True
autodoc_member_order = "bysource"
autodoc_typehints = "description"
autosummary_generate = False

# Intersphinx (offline-safe: disabled unless SPHINX_INTERSPHINX=1 during online builds)
intersphinx_mapping = {}
if os.environ.get("SPHINX_INTERSPHINX") == "1":
    intersphinx_mapping = {
        "python": ("https://docs.python.org/3/", None),
        "numpy": ("https://numpy.org/doc/stable/", None),
        "matplotlib": ("https://matplotlib.org/stable/", None),
        "pyarrow": ("https://arrow.apache.org/docs/", None),
    }

copybutton_prompt_text = r">>> |\.\.\. |\$ "
copybutton_prompt_is_regexp = True


def _normalize_canonical_url(app, pagename, templatename, context, doctree):
    """Strip /index.html from canonical URLs to match Cloudflare Pages clean directory URLs."""
    pageurl = context.get("pageurl")
    if isinstance(pageurl, str) and pageurl.endswith("/index.html"):
        context["pageurl"] = pageurl[: -len("index.html")]


def setup(app):
    app.connect("html-page-context", _normalize_canonical_url, priority=900)

