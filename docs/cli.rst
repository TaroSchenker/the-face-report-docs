Command-Line Interface
======================

Installing ``face-proportions-stats`` provides the ``face-proportions`` console
entry point (also invocable via ``python -m face_proportions_stats``).

Subcommands
-----------

``ratios``
^^^^^^^^^^

Compute geometric facial proportion ratios and the deterministic shape estimate:

.. code-block:: bash

   face-proportions ratios --length 19.2 --cheekbone 14.0 --forehead 13.1 --jaw 11.5
   face-proportions ratios --length 16.4 --cheekbone 14.4 --forehead 13.8 --jaw 13.3 --jaw-corner angular --json

``thirds``
^^^^^^^^^^

Normalize vertical facial thirds to percentages and compute deviation from equal ``1/3`` balance:

.. code-block:: bash

   face-proportions thirds --upper 6.2 --middle 6.5 --lower 6.5 --json

``symmetry``
^^^^^^^^^^^^

Compute geometric bilateral symmetry ratios from one or more ``LEFT:RIGHT`` positive numeric pairs:

.. code-block:: bash

   face-proportions symmetry 4.1:4.0 6.5:6.4 5.2:5.1 --json

``classify``
^^^^^^^^^^^^

Inspect the 4-question 81-path classifier or run a classification path directly:

.. code-block:: bash

   face-proportions classify --list-questions
   face-proportions classify --face-length 1 --forehead 2 --jaw-width 2 --jawline 1 --json

``styles``
^^^^^^^^^^

Look up offline eyewear, hairstyle, and beard guides (or pass ``--live`` to query
`thefacereport.com/api/v1/face-shape-styles <https://thefacereport.com/developers>`_):

.. code-block:: bash

   face-proportions styles oval --category eyewear
   face-proportions styles heart --category all --json

``stats`` & ``dataset``
^^^^^^^^^^^^^^^^^^^^^^^

Query the bundled 2,048,842-analysis face-shape distribution or map a 0–100 geometric
symmetry score to its empirical percentile band:

.. code-block:: bash

   face-proportions stats --json
   face-proportions stats --shape oval
   face-proportions dataset --symmetry-score 83.4 --json

``export-arrow``
^^^^^^^^^^^^^^^^

Export all bundled reference datasets to Apache Parquet (``.parquet``) and/or Apache
Arrow IPC / Feather v2 (``.feather``) alongside ``SHA256SUMS.txt`` (requires the
``[arrow]`` extra):

.. code-block:: bash

   face-proportions export-arrow --output-dir ./arrow-export --format both --compression zstd --json
