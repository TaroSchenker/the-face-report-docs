Getting Started
===============

The Face Report maintains two complementary MIT-licensed Python packages backed by
our CC-BY 4.0 aggregate reference dataset (`2,048,842` analyses from August–October
2026, Zenodo DOI `10.5281/zenodo.24868025 <https://doi.org/10.5281/zenodo.24868025>`_):

1. **``face-proportions-stats``** — Pure-Python geometric facial proportion math,
   81-path face-shape style guide engine, CLI, bundled CSV/Parquet/Feather datasets,
   and optional ``pyarrow`` columnar I/O & compute kernels.
2. **``mpl-face-proportions``** — Matplotlib visualization toolkit built on standard
   ``Axes`` conventions for schematics, polar ratio radars, symmetry profiles, and
   empirical benchmark plots.

Installation
------------

Core library (zero third-party dependencies, Python ``>=3.9``):

.. code-block:: bash

   pip install git+https://github.com/TaroSchenker/face-proportions-stats.git@v1.1.0

With Apache Arrow / Parquet / Feather v2 support (``pyarrow>=12.0``):

.. code-block:: bash

   pip install "face-proportions-stats[arrow] @ git+https://github.com/TaroSchenker/face-proportions-stats.git@v1.1.0"

Matplotlib visualization toolkit (``matplotlib>=3.7``, ``numpy>=1.23``):

.. code-block:: bash

   pip install git+https://github.com/TaroSchenker/mpl-face-proportions.git@v1.0.0

End-to-End Quickstart
---------------------

Compute deterministic geometric ratios, load the bundled Apache Parquet reference
table with ``pyarrow``, and render a Matplotlib proportion dashboard:

.. code-block:: python

   import face_proportions_stats as fps
   import mpl_face_proportions as mfp

   # 1. Deterministic geometric proportion ratios
   props = fps.compute_proportions(
       face_length=19.2,
       cheekbone_width=14.0,
       forehead_width=13.1,
       jaw_width=11.5,
   )
   print(props["estimated_shape"], props["ratios"])

   # 2. Load bundled Apache Parquet dataset (requires [arrow])
   shapes_table = fps.load_bundled_parquet("face_shape_stats")
   print(shapes_table.schema)

   # 3. Plot empirical shape distribution directly from the Arrow Table
   ax = mfp.plot_shape_distribution(data=shapes_table, highlight=props["estimated_shape"])
   ax.figure.savefig("shape_distribution.png", dpi=150, bbox_inches="tight")

   # 4. Compose a full 2x2 geometric summary dashboard
   fig, panels = mfp.plot_proportion_dashboard(
       face_length=19.2,
       cheekbone_width=14.0,
       forehead_width=13.1,
       jaw_width=11.5,
       upper_third=6.2,
       middle_third=6.5,
       lower_third=6.5,
       symmetry_score=83.4,
   )
   fig.savefig("proportion_dashboard.png", dpi=150, bbox_inches="tight")

REST API & MCP Integration
--------------------------

For language-agnostic HTTP access without installing Python packages, The Face Report
also publishes public read-only JSON endpoints (``/api/v1/face-shape-styles`` and
``/api/v1/face-shape-stats``) and a Streamable HTTP Model Context Protocol (MCP)
endpoint documented at `thefacereport.com/developers <https://thefacereport.com/developers>`_.
