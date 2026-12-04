.. _scripts-item_radio:

item (radio)
============

:Soft Override: True

:Is Variant of: :ref:`item <scripts-item>`

The item block is used to create items in the game, from weapons to food and clothing. The parameters available in this block mostly depend on the type of item you are creating, set with `ItemType <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_.

To get started, create a simple item structure by setting that parameter up correctly, then add more parameters as you need. For example, for a normal item:

.. code-block:: zedscripts

   module yourModule
   {
     item yourID
     {
       ItemType = base:normal,
       ...
     }
   }

To add a name to display for your item, you need to add the item full type, that is its ``module.id``\ , inside the `ItemName <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#itemname>`_ translation file. Taking the example from above, your translation file would be:

.. code-block:: json

   {
     "yourModule.yourID": "Your Item Name"
   }


Hierarchy
---------

This block can be a child of the following blocks:

- :ref:`module <scripts-module>`



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False


Parameters
----------

.. _scripts-item-(radio)-acceptmediatype:

.. attribute:: AcceptMediaType
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``-1``

Specifies the type of media that is accepted by the item type radio item. When set to ``0``\ , the accepted items will be CDs, and when set to ``1``\ , the accepted items will be tapes.


.. _scripts-item-(radio)-canbeequipped:

.. attribute:: CanBeEquipped
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Needs to reference a valid `BodyLocation <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-bodylocation>`_ value which will serve as the equipment location.


