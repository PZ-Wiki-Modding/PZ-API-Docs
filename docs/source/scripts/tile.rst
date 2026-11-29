.. _scripts-tile:

tile
====

:Soft Override: Unknown

Defines some tile properties of a specific tile on a tileset.


Hierarchy
---------

This block can be a child of the following blocks:

- :ref:`tileset <scripts-tileset>`

This block can have the following child blocks:

- :ref:`box <scripts-box>`
- :ref:`cylinder <scripts-cylinder>`
- :ref:`polygon <scripts-polygon>`
- ``properties``



ID
--

This block should have no ID.


Parameters
----------

.. _scripts-tile-animation:

.. attribute:: animation
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-tile-animationtime:

.. attribute:: animationTime
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-tile-isprofessiontrait:

.. attribute:: IsProfessionTrait
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-tile-modelscript:

.. attribute:: modelScript
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`model <scripts-model>`, with :ref:`scripts-module`

No description provided.


.. _scripts-tile-rotate:

.. attribute:: rotate
   :noindex:

:Type: array of integer, separator: `` `` (min: 3, max: 3)

No description provided.


.. _scripts-tile-runtime:

.. attribute:: runtime
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-tile-scale:

.. attribute:: scale
   :noindex:

:Type: array of float, separator: `` ``

No description provided.


.. _scripts-tile-translate:

.. attribute:: translate
   :noindex:

:Type: array of integer, separator: `` `` (min: 3, max: 3)

No description provided.


.. _scripts-tile-xy:

.. attribute:: xy
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

The position of the tile in the tileset.

If inside a `tileGeometry.txt <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/root_files/tilegeometry.html>`_ file, the separator is ``x`` but when inside a `spriteModels.txt <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/root_files/spritemodels.html>`_


