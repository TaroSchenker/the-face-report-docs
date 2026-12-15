mpl-face-proportions (Matplotlib Gallery)
=========================================

`mpl-face-proportions <https://github.com/TaroSchenker/mpl-face-proportions>`_ is an
MIT-licensed Matplotlib extension package for visualizing geometric facial proportions,
scaled Bezier schematics, normalized ratio radar charts, bilateral landmark symmetry
profiles, and empirical proportion distributions.

Every plotting function follows Matplotlib ``Axes`` conventions: pass an existing
``ax`` to embed any chart in a custom ``plt.subplots()`` or ``GridSpec`` layout, or
omit ``ax=None`` to create a styled figure automatically.

Installation
------------

.. code-block:: bash

   pip install git+https://github.com/TaroSchenker/mpl-face-proportions.git@v1.0.0

Gallery of Visualizers
----------------------

1. Scaled Geometric Facial Schematic
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:func:`~mpl_face_proportions.plots.plot_facial_schematic` renders a symmetric cubic
Bezier ``PathPatch`` contour scaled directly to caller-supplied linear measurements,
with caliper dimension arrows and vertical-third brackets.

.. code-block:: python

   import mpl_face_proportions as mfp

   ax = mfp.plot_facial_schematic(
       face_length=19.2,
       cheekbone_width=14.0,
       forehead_width=13.1,
       jaw_width=11.5,
       upper_third=6.2,
       middle_third=6.5,
       lower_third=6.5,
       jaw_corner="in_between",
       unit="cm",
   )

.. figure:: /_static/gallery/facial_schematic.png
   :alt: Scaled geometric facial proportion schematic with caliper dimensions
   :align: center
   :width: 68%

   Scaled Bezier schematic rendered with ``plot_facial_schematic()``.

2. Multi-Profile Polar Ratio Radar
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:func:`~mpl_face_proportions.plots.plot_proportion_radar` compares one or more
:class:`~mpl_face_proportions.geometry.ProportionProfile` objects across five
normalized geometric axes with an optional shaded central proportion band.

.. code-block:: python

   import mpl_face_proportions as mfp

   profiles = [
       mfp.ProportionProfile(**mfp.CANONICAL_PROFILES["oval"], label="Oval"),
       mfp.ProportionProfile(**mfp.CANONICAL_PROFILES["square"], label="Square"),
       mfp.ProportionProfile(**mfp.CANONICAL_PROFILES["heart"], label="Heart"),
   ]
   ax = mfp.plot_proportion_radar(profiles)

.. figure:: /_static/gallery/proportion_radar.png
   :alt: Polar proportion radar comparing Oval, Square, and Heart profiles
   :align: center
   :width: 72%

   Normalized 5-axis polar radar comparing three canonical profiles.

3. Empirical Face-Shape Distribution (2.05M Analyses)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:func:`~mpl_face_proportions.plots.plot_shape_distribution` plots either ranked share
bars (``mode="share"``) or grouped monthly counts (``mode="monthly"``) from the bundled
CC-BY 4.0 reference CSVs or any caller-supplied ``pyarrow.Table`` / sequence of dicts.

.. code-block:: python

   import mpl_face_proportions as mfp

   ax = mfp.plot_shape_distribution(mode="share", highlight="oval")

.. figure:: /_static/gallery/shape_distribution.png
   :alt: Empirical face-shape analysis share across 2,048,842 analyses
   :align: center
   :width: 82%

   Face-shape frequency distribution across 2,048,842 analyses (Aug–Oct 2026).

4. Symmetry-Score Band Distribution & Cumulative Percentile Curve
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:func:`~mpl_face_proportions.plots.plot_symmetry_distribution` combines a bar chart of
the seven empirical symmetry-score bands (``n = 2,015,960``) with a twin-axis CDF
curve and an optional caller score callout.

.. code-block:: python

   import mpl_face_proportions as mfp

   ax = mfp.plot_symmetry_distribution(score=83.4, show_cdf=True)

.. figure:: /_static/gallery/symmetry_distribution.png
   :alt: Symmetry-score band histogram and cumulative percentile curve
   :align: center
   :width: 82%

   Symmetry-score distribution and cumulative percentile curve with score callout.

5. Anthropometric Ratio Phase Space
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:func:`~mpl_face_proportions.plots.plot_proportion_space` plots the 2D
``Length / Cheekbone Width`` vs. ``Jaw / Cheekbone Width`` plane with deterministic
bucket threshold lines, canonical shape reference markers, cohort scatter, and a
highlighted subject star.

.. code-block:: python

   import mpl_face_proportions as mfp

   focal = mfp.ProportionProfile.from_measurements(19.2, 14.0, 13.1, 11.5, label="Example subject")
   ax = mfp.plot_proportion_space(samples=samples, highlight=focal)

.. figure:: /_static/gallery/proportion_space.png
   :alt: 2D anthropometric ratio space with decision threshold lines
   :align: center
   :width: 78%

   2D geometric ratio space showing threshold boundaries and sample dispersion.

6. Composed 2×2 Summary Dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:func:`~mpl_face_proportions.plots.plot_proportion_dashboard` assembles a four-panel
``GridSpec`` summary figure combining the schematic, polar radar, ratio space, and
either the empirical symmetry distribution or vertical facial thirds balance.

.. code-block:: python

   import mpl_face_proportions as mfp

   fig, panels = mfp.plot_proportion_dashboard(
       face_length=19.2,
       cheekbone_width=14.0,
       forehead_width=13.1,
       jaw_width=11.5,
       upper_third=6.2,
       middle_third=6.5,
       lower_third=6.5,
       symmetry_score=83.4,
       label="Example Subject",
   )

.. figure:: /_static/gallery/proportion_dashboard.png
   :alt: Multi-panel 2x2 facial proportion dashboard
   :align: center
   :width: 96%

   Multi-panel summary dashboard generated by ``plot_proportion_dashboard()``.

PyArrow & ``face-proportions-stats`` Interoperability
-----------------------------------------------------

``plot_shape_distribution`` and ``plot_symmetry_distribution`` directly accept
``pyarrow.Table`` instances returned by :mod:`face_proportions_stats.arrow_io`, and
:meth:`~mpl_face_proportions.geometry.ProportionProfile.from_mapping` directly accepts
dictionaries returned by :func:`~face_proportions_stats.ratios.compute_proportions`:

.. code-block:: python

   import face_proportions_stats as fps
   import mpl_face_proportions as mfp

   table = fps.load_bundled_parquet("face_shape_stats")
   ax = mfp.plot_shape_distribution(data=table)

For styling guides, live interactive measurement tools, and public REST endpoints, see
`thefacereport.com <https://thefacereport.com/>`_ and
`thefacereport.com/developers <https://thefacereport.com/developers>`_.
