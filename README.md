# the-face-report-docs

Sphinx documentation source (using the **PyData Sphinx Theme**) for The Face Report's open-source Python packages and CC-BY 4.0 datasets, hosted at **[docs.thefacereport.com](https://docs.thefacereport.com/)**:

- **[`face-proportions-stats`](https://github.com/TaroSchenker/face-proportions-stats)** — Zero-dependency Python facial proportion geometry library, CLI, and Apache Arrow / Parquet / Feather v2 distributions of the 2,048,842-analysis CC-BY 4.0 reference dataset (`DOI 10.5281/zenodo.24868025`).
- **[`mpl-face-proportions`](https://github.com/TaroSchenker/mpl-face-proportions)** — Matplotlib visualization toolkit for geometric facial proportion schematics, polar ratio radars, symmetry profiles, and empirical benchmarks.

## Building Locally

```bash
pip install -r requirements.txt
sphinx-build -b html -W --keep-going docs docs/_build/html
```

## Links

- Live Documentation: https://docs.thefacereport.com/
- Website: https://thefacereport.com/
- Developer REST API & MCP: https://thefacereport.com/developers
- Statistics & Methodology: https://thefacereport.com/guides/face-shape-statistics
