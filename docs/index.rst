The Face Report Open-Source Python & Data Documentation
=======================================================

.. rst-class:: lead

   Open-source Python libraries, Apache Arrow / Parquet dataset distributions, and
   Matplotlib anthropometric visualization tools maintained by
   `The Face Report <https://thefacereport.com/>`_.

.. note::

   All proportion ratios, symmetry indices, and aggregate tables documented here are
   **purely geometric measurements and empirical frequency summaries** intended for
   visualization, eyewear/hairstyle reference guides, and reproducible data analysis.
   They are not medical, clinical, diagnostic, or attractiveness tools.

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card:: Getting Started
      :link: getting-started
      :link-type: doc

      Install the zero-dependency ``face-proportions-stats`` library, enable optional
      ``[arrow]`` Parquet/Feather I/O, or add ``mpl-face-proportions`` for plotting.

   .. grid-item-card:: Apache Arrow & Parquet Datasets
      :link: arrow/index
      :link-type: doc

      Typed ``pyarrow`` schemas, SHA-256 verified ``.parquet`` and ``.feather``
      distributions of the 2,048,842-analysis CC-BY 4.0 dataset, and vectorized
      ``pyarrow.compute`` batch kernels.

   .. grid-item-card:: Matplotlib Plotting Gallery
      :link: mpl-face-proportions/index
      :link-type: doc

      Publication-ready Matplotlib visualizations: scaled Bezier facial schematics,
      polar ratio radars, proportion phase space, and 2.05M empirical distributions.

   .. grid-item-card:: API & CLI Reference
      :link: api/index
      :link-type: doc

      Complete Sphinx ``autodoc`` reference with inspectable Python source code for
      ``face_proportions_stats`` and ``mpl_face_proportions``, plus CLI usage.

Ecosystem & Primary Resources
-----------------------------

* **Website:** `thefacereport.com <https://thefacereport.com/>`_
* **Public REST API, Style Embed & MCP Docs:** `thefacereport.com/developers <https://thefacereport.com/developers>`_
* **Published 2,048,842-Analysis Statistics & Methodology:** `thefacereport.com/guides/face-shape-statistics <https://thefacereport.com/guides/face-shape-statistics>`_
* **Interactive Face Shape Tool:** `thefacereport.com/tools/face-shape <https://thefacereport.com/tools/face-shape>`_
* **Zenodo Archive (CC-BY 4.0):** `DOI 10.5281/zenodo.24868025 <https://doi.org/10.5281/zenodo.24868025>`_
* **Source Repositories (MIT):**
  `face-proportions-stats <https://github.com/TaroSchenker/face-proportions-stats>`_ ·
  `mpl-face-proportions <https://github.com/TaroSchenker/mpl-face-proportions>`_

.. toctree::
   :maxdepth: 2
   :hidden:

   getting-started
   arrow/index
   mpl-face-proportions/index
   methodology
   cli
   api/index
