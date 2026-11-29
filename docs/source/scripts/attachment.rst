.. _scripts-attachment:

attachment
==========

:Soft Override: Unknown

Defines an attachment point on a `model <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html>`_ or `vehicle <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/vehicle.html>`_ block. The ID is the attachment name, it can be a custom ID or an existing one often used to define specific attachments. While manually modifying the attachment block is definitely possible, it is recommended to use the `attachment editor <https://pzwiki.net/wiki/Attachment_Editor>`_ to create and edit those attachments.

The syntax of this block should be as follows:

.. code-block:: zedscripts

   model upperScriptDefinition
   {
       ...
       attachment attachmentPointName
       {
           ...
       }
       ...
   }

For example:

.. code-block:: zedscripts

   model Burger
   {
       mesh = Burger,

       attachment Bip01_Prop2
       {
           offset = 0.0142 0.0401 0.0000,
           rotate = -23.3606 21.2788 37.5386,
           scale = 0.8280,
       }
   }

For a full list of attachment points, see the `attachment <https://pzwiki.net/wiki/Attachment_(scripts)#Attachment_Points>`_ page on the PZ Wiki.


Hierarchy
---------

This block can be a child of the following blocks:

- :ref:`model <scripts-model>`
- :ref:`template <scripts-template>`
- :ref:`vehicle <scripts-vehicle>`



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False


Parameters
----------

.. _scripts-attachment-bone:

.. attribute:: bone
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

The name of the bone to which the model is attached to.

.. code-block:: zedscripts

   bone = Bip01_L_Hand,


.. _scripts-attachment-offset:

.. attribute:: offset
   :noindex:

:Type: array of float, separator: `` `` (min: 3, max: 3)

The position offset of the model relative to the bone. This is a vector in the format ``x y z``. ``zedscripts
offset = -0.0300 -0.1020 0.1210,``


.. _scripts-attachment-rotate:

.. attribute:: rotate
   :noindex:

:Type: array of float, separator: `` `` (min: 3, max: 3)

The rotation of the model relative to the bone. This is a vector in the format ``x y z``. The values are degrees.

.. code-block:: zedscripts

   rotate = -60.0000 -49.0000 -3.0000,


.. _scripts-attachment-scale:

.. attribute:: scale
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

The scale multiplier applied to the model attached to this attachment point.

.. code-block:: zedscripts

   scale = 0.5,


.. _scripts-attachment-zoffset:

.. attribute:: zoffset
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


