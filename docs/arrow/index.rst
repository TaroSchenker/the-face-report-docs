Apache Arrow, Parquet & Feather Datasets
========================================

``face-proportions-stats`` ``v1.1.0`` distributes The Face Report's first-party
CC-BY 4.0 aggregate reference tables (`2,048,842` face-shape analyses and
`2,015,960` symmetry-score analyses, August–October 2026;
`DOI 10.5281/zenodo.24868025 <https://doi.org/10.5281/zenodo.24868025>`_) in
**Apache Parquet (``.parquet``)** and **Apache Arrow IPC / Feather v2 (``.feather``)**
formats alongside explicit ``pyarrow.Schema`` definitions and vectorized
``pyarrow.compute`` batch kernels.

Arrow Components Used
---------------------

* **``pyarrow.Schema`` & embedded provenance metadata:** Explicit non-nullable typed
  column schemas (``date32``, ``int64``, ``float64``, ``int8``, ``list<string>``)
  carrying CC-BY 4.0 license, DOI, source URL, and methodology notes in schema metadata.
* **``pyarrow.parquet``:** Zstd-compressed columnar Parquet files with column statistics
  and projection pushdown via :func:`~face_proportions_stats.arrow_io.load_bundled_parquet`,
  :func:`~face_proportions_stats.arrow_io.write_parquet`, and
  :func:`~face_proportions_stats.arrow_io.read_parquet`.
* **``pyarrow.feather`` & ``pyarrow.ipc``:** Zero-copy memory-mappable Feather v2 files
  and Arrow IPC streaming serialization via
  :func:`~face_proportions_stats.arrow_io.load_bundled_feather`,
  :func:`~face_proportions_stats.arrow_io.write_feather`,
  :func:`~face_proportions_stats.arrow_io.write_arrow_stream`, and
  :func:`~face_proportions_stats.arrow_io.read_arrow_stream`.
* **``pyarrow.compute`` & Arrow PyCapsule interface:** Vectorized batch ratio math and
  81-path shape estimation in
  :func:`~face_proportions_stats.arrow_io.compute_proportions_arrow` accepting
  ``pyarrow.Table``, ``pyarrow.RecordBatch``, or any ``__arrow_c_stream__`` producer
  (such as DuckDB or Polars).

Available Tables & Typed Schemas
--------------------------------

1. ``face_shape_stats`` (6 rows — 2,048,842 analyses)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 32 16 52

   * - Column
     - Arrow Type
     - Description
   * - ``period_start_utc``
     - ``date32``
     - Aggregation window start date (``2026-08-01``).
   * - ``period_end_utc``
     - ``date32``
     - Aggregation window end date (``2026-10-31``).
   * - ``face_shape``
     - ``string``
     - Display label (``Oval``, ``Oblong``, ``Square``, ``Round``, ``Heart``, ``Diamond``).
   * - ``shape_slug``
     - ``string``
     - Normalized lowercase slug.
   * - ``analyses``
     - ``int64``
     - Total analyses classified as this shape across the 3-month window.
   * - ``share_percent``
     - ``float64``
     - Percentage share of ``denominator_analyses`` (rounded to 1 decimal place).
   * - ``denominator_analyses``
     - ``int64``
     - Total window analyses (``2,048,842``).
   * - ``analyses_august`` / ``september`` / ``october``
     - ``int64``
     - Monthly analysis counts for August, September, and October 2026.
   * - ``engine_version``
     - ``string``
     - Measurement engine tag (``2026-07-22-symmetry-v3-face-shape-v2``).
   * - ``extracted_utc``
     - ``date32``
     - Extraction timestamp date (``2026-11-12``).

2. ``face_shape_monthly`` (18 rows — tidy monthly breakdown)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Normalized long-format table with ``month`` (``string``), ``month_start_utc``
(``date32``), ``face_shape`` (``string``), ``shape_slug`` (``string``), ``analyses``
(``int64``), ``monthly_total_analyses`` (``int64``), ``monthly_share_percent``
(``float64``), ``engine_version`` (``string``), and ``extracted_utc`` (``date32``).

3. ``symmetry_bands`` (7 rows — 2,015,960 analyses)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Empirical symmetry-score frequency bands with ``symmetry_score_band`` (``string``),
``min_score`` / ``max_score`` (``float64``), ``analyses`` (``int64``),
``share_percent`` (``float64``), ``cumulative_analyses`` (``int64``),
``cumulative_share_percent`` (``float64``), and
``base_analyses_with_stored_symmetry_count`` (``int64``).

4. ``classification_paths`` (81 rows — deterministic 4-question lookup)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Complete ``0000``–``2222`` decision table with ``code`` (``string``), four ``int8``
bucket columns (``face_length_bucket``, ``forehead_bucket``, ``jaw_width_bucket``,
``jawline_bucket``), ``primary_shape`` (``string``), ``candidate_shapes``
(``list<string>``), and ``candidate_count`` (``int8``).

PyArrow Usage Examples
----------------------

Reading bundled Parquet and Feather tables:

.. code-block:: python

   import pyarrow.compute as pc
   import face_proportions_stats as fps

   shapes = fps.load_bundled_parquet("face_shape_stats")
   monthly = fps.load_bundled_feather("face_shape_monthly")
   bands = fps.to_arrow_table("symmetry_bands")

   # Verify total analyses via pyarrow.compute
   assert pc.sum(shapes["analyses"]).as_py() == 2_048_842
   assert pc.sum(bands["analyses"]).as_py() == 2_015_960

   # Inspect embedded CC-BY 4.0 / DOI schema metadata
   meta = {k.decode(): v.decode() for k, v in shapes.schema.metadata.items()}
   print(meta["license"], meta["doi"])

Vectorized Batch Ratio Computation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``compute_proportions_arrow()`` computes all four geometric ratios and runs the
81-path face-shape lookup purely inside ``pyarrow.compute`` C++ kernels without
row-by-row Python loops:

.. code-block:: python

   import pyarrow as pa
   import face_proportions_stats as fps

   measurements = pa.table({
       "face_length": [19.2, 16.4, 21.8, 18.8],
       "cheekbone_width": [14.0, 14.3, 13.6, 14.1],
       "forehead_width": [13.1, 13.7, 13.0, 14.2],
       "jaw_width": [11.5, 13.2, 11.4, 10.2],
       "jaw_corner": ["in_between", "angular", "rounded", "in_between"],
   })

   enriched = fps.compute_proportions_arrow(measurements)
   print(enriched.select(["length_to_width", "jaw_to_cheekbone", "proportion_code", "estimated_shape"]))

Exporting & Streaming Arrow Data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   import io
   import face_proportions_stats as fps

   # Write all four tables as Parquet + Feather with SHA256SUMS.txt
   manifest = fps.export_all_datasets("./arrow-export", formats=("parquet", "feather"))

   # Zero-copy Arrow IPC wire stream round-trip
   buf = io.BytesIO()
   fps.write_arrow_stream(buf, dataset="face_shape_monthly")
   restored = fps.read_arrow_stream(buf.getvalue())

Verified Release Assets (v1.1.0)
--------------------------------

All Parquet and Feather v2 files are attached to
`GitHub Release v1.1.0 <https://github.com/TaroSchenker/face-proportions-stats/releases/tag/v1.1.0>`_
with SHA-256 checksums:

.. code-block:: text

   3bcb2a090d2566f5e2835eddceea7d9cd98d17cc08818e132d29641ad362dddc  face-shape-statistics-2026-08-01-to-2026-10-31-v1.parquet
   7ed04ba4c0dab43e5a698fbf01e0d9bd0cc009e76563c9a5d3dfd951099abb2a  face-shape-statistics-2026-08-01-to-2026-10-31-v1.feather
   fcb09acfb28778ad69290cb3034c80178a30cb10eb83c3ac4bc6c978e88ef4d6  face-shape-monthly-2026-08-01-to-2026-10-31-v1.parquet
   4dae09d0c2f16e6d50f6e9d0b1b07db68da2a133b1d8ef4073521ec45f605ea5  face-shape-monthly-2026-08-01-to-2026-10-31-v1.feather
   4275c77819baffd841d4d030833e53feb3037fbff2aac0f7c90ac3f0b10284f0  symmetry-score-bands-2026-08-01-to-2026-10-31-v1.parquet
   ddbe6143ef28ee1b6db56607952c16aacd3a675aea865b01872261cfe65653ff  symmetry-score-bands-2026-08-01-to-2026-10-31-v1.feather
   ffe45ca31cc0137940a7416be076cc92f8b1b027a222375cbd8530a754d00168  face-shape-classification-paths-v1.parquet
   3fe71c7cd788582bc17f05988b07e7ce2e256352ff691992e63836e10290d1e1  face-shape-classification-paths-v1.feather

See also `thefacereport.com/developers <https://thefacereport.com/developers>`_ and
`thefacereport.com/guides/face-shape-statistics <https://thefacereport.com/guides/face-shape-statistics>`_
for REST API access and dataset methodology notes.
