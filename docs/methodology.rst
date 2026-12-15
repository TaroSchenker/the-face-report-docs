Methodology & Reference Dataset
===============================

This page documents the exact deterministic formulas implemented in
``face-proportions-stats`` and ``mpl-face-proportions``, along with the provenance and
caveats of The Face Report's CC-BY 4.0 aggregate reference dataset.

Deterministic Geometric Ratios
------------------------------

Given four positive linear measurements in any consistent unit (millimeters,
centimeters, inches, or pixels) — face length :math:`L`, cheekbone width :math:`W_c`,
forehead width :math:`W_f`, and jaw width :math:`W_j`:

* **Length-to-width ratio:** ``L / W_c`` (buckets: ``< 1.20`` -> ``0``, ``1.20–1.50`` -> ``1``, ``>= 1.50`` -> ``2``)
* **Forehead-to-cheekbone ratio:** ``W_f / W_c`` (buckets: ``< 0.88`` -> ``0``, ``0.88–0.98`` -> ``1``, ``>= 0.98`` -> ``2``)
* **Jaw-to-cheekbone ratio:** ``W_j / W_c`` (buckets: ``>= 0.90`` -> ``0``, ``0.78–0.90`` -> ``1``, ``< 0.78`` -> ``2``)
* **Forehead-to-jaw ratio:** ``W_f / W_j``
* **Jawline corner qualifier:** ``"rounded"`` (``0``), ``"in_between"`` (``1``), or ``"angular"`` (``2``)

The four discrete bucket digits form a 4-character code in ``0000``–``2222`` (81 paths)
mapping deterministically to primary and secondary face-shape labels across the six
canonical styling shapes (``oval``, ``round``, ``square``, ``heart``, ``diamond``,
``oblong``).

Vertical Facial Thirds
----------------------

Given positive heights for the upper (:math:`h_u`), middle (:math:`h_m`), and lower
(:math:`h_l`) facial thirds with sum :math:`H = h_u + h_m + h_l`, each third is
normalized to ``100 * h_i / H`` and compared against the equal-thirds benchmark of
``33.33%``.

Bilateral Distance Symmetry Index
---------------------------------

Given :math:`k \ge 1` paired left/right positive distances :math:`(L_i, R_i)` from a
facial midline:

.. code-block:: text

   pair_ratio_i = min(L_i, R_i) / max(L_i, R_i)    in (0, 1]
   symmetry_index = (1 / k) * sum(pair_ratio_i)
   symmetry_percent = 100 * symmetry_index

Aggregate Reference Dataset (Aug–Oct 2026)
------------------------------------------

Published under **CC-BY 4.0** by `The Face Report <https://thefacereport.com/>`_
(full methodology at `thefacereport.com/guides/face-shape-statistics <https://thefacereport.com/guides/face-shape-statistics>`_,
archived at `Zenodo DOI 10.5281/zenodo.24868025 <https://doi.org/10.5281/zenodo.24868025>`_).

.. important::

   **Sampling & scope caveat:** Shares represent **analyses** run on The Face Report
   between ``2026-08-01`` and ``2026-10-31`` (engine version
   ``2026-07-22-symmetry-v3-face-shape-v2``), **not** unique individuals or a
   demographic population sample. A visitor who ran the analyzer twice is counted twice.

Face-Shape Distribution (``n = 2,048,842`` Analyses)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 16 14 16 18 18

   * - Face Shape
     - Analyses
     - Share (%)
     - Aug 2026
     - Sep 2026
     - Oct 2026
   * - Oval
     - 1,003,805
     - 49.0%
     - 233,629
     - 351,258
     - 418,918
   * - Oblong
     - 296,546
     - 14.5%
     - 70,060
     - 102,285
     - 124,201
   * - Square
     - 291,996
     - 14.3%
     - 70,787
     - 106,004
     - 115,205
   * - Round
     - 203,369
     - 9.9%
     - 49,573
     - 71,790
     - 82,006
   * - Heart
     - 142,197
     - 6.9%
     - 34,207
     - 48,794
     - 59,196
   * - Diamond
     - 110,929
     - 5.4%
     - 27,039
     - 39,920
     - 43,970

Symmetry-Score Bands (``n = 2,015,960`` Analyses)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 22 20 18 20 20

   * - Symmetry Band
     - Analyses
     - Band Share (%)
     - Cumulative Analyses
     - Cumulative Share (%)
   * - Below 50
     - 268,260
     - 13.3%
     - 268,260
     - 13.31%
   * - 50 to 59
     - 157,349
     - 7.8%
     - 425,609
     - 21.11%
   * - 60 to 69
     - 273,769
     - 13.6%
     - 699,378
     - 34.69%
   * - 70 to 79
     - 467,439
     - 23.2%
     - 1,166,817
     - 57.88%
   * - 80 to 89
     - 650,936
     - 32.3%
     - 1,817,753
     - 90.17%
   * - 90 to 94
     - 189,333
     - 9.4%
     - 2,007,086
     - 99.56%
   * - 95 to 100
     - 8,874
     - 0.4%
     - 2,015,960
     - 100.00%
