.. _scripts-item_food:

item (food)
===========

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

.. _scripts-item-(food)-badcold:

.. attribute:: BadCold
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`




.. _scripts-item-(food)-badinmicrowave:

.. attribute:: BadInMicrowave
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

No description provided.


.. _scripts-item-(food)-calories:

.. attribute:: Calories
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

The following stats are directly linked to the player's `nutrition <https://pzwiki.net/wiki/Nutrition>`_\ , which are hidden stats that will impact the player's weight gains and more (positive values will increase the stat when eaten):


* `Calories <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-calories>`_
* `Carbohydrates <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-carbohydrates>`_
* `Lipids <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-lipids>`_
* `Proteins <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-proteins>`_


.. _scripts-item-(food)-cannedfood:

.. attribute:: CannedFood
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

`CannedFood <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-cannedfood>`_ will mark the item as a canned food which will impact how it is spawned in the world. It will also impact the type of item where instead of being "Food" it will be "CannedFood".


.. _scripts-item-(food)-carbohydrates:

.. attribute:: Carbohydrates
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`Calories <scripts-item_food-calories>`.


.. _scripts-item-(food)-dangerousuncooked:

.. attribute:: DangerousUncooked
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

If true, the item will cause food poisoning when eaten raw. Used for example for raw meat. The `iron gut <https://pzwiki.net/wiki/Iron_Gut>`_ trait will stop you from getting sick from eating a raw food with the `tag <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-tags>`_ ``Egg``. The severity of the food poisoning is not impacted by traits or other criteria, only by the quantity of food you eat.


.. _scripts-item-(food)-daysfresh:

.. attribute:: DaysFresh
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1000000000``

`DaysFresh <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-daysfresh>`_ sets how many days this food item will stay fresh with default sandbox settings. `DaysTotallyRotten <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-daystotallyrotten>`_ sets how many days this food item will take to rot.

`Icon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-icon>`_ provides the ability to set a different icon for the rotten and stale version of the food.


.. _scripts-item-(food)-daystotallyrotten:

.. attribute:: DaysTotallyRotten
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1000000000``

See parameter :ref:`DaysFresh <scripts-item_food-daysfresh>`.


.. _scripts-item-(food)-flureduction:

.. attribute:: fluReduction
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

When eating this food item, the player cold or pain will be reduced by the percentage of the food being eaten times respectively the values of `fluReduction <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-flureduction>`_ and `painReduction <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-painreduction>`_.


.. _scripts-item-(food)-lipids:

.. attribute:: Lipids
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`Calories <scripts-item_food-calories>`.


.. _scripts-item-(food)-oncooked:

.. attribute:: OnCooked
   :noindex:

:Type: callback

No description provided.


.. _scripts-item-(food)-packaged:

.. attribute:: Packaged
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Setting this to ``true`` will add readable content on the food item, which will display the `nutrional information <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-calories>`_ of the food item.


.. _scripts-item-(food)-painreduction:

.. attribute:: painReduction
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`fluReduction <scripts-item_food-flureduction>`.


.. _scripts-item-(food)-poison:

.. attribute:: Poison
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

:Default: ``False``

See parameter :ref:`PoisonPower <scripts-item-poisonpower>`.


.. _scripts-item-(food)-proteins:

.. attribute:: Proteins
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`Calories <scripts-item_food-calories>`.


.. _scripts-item-(food)-removenegativeeffectoncooked:

.. attribute:: RemoveNegativeEffectOnCooked
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

See parameter :ref:`IsCookable <scripts-item-iscookable>`.


.. _scripts-item-(food)-replaceoncooked:

.. attribute:: ReplaceOnCooked
   :noindex:

:Type: array of string, separator: ``;``

A list of `items <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html>`_ that will replace the cooked item by adding them to the player's inventory.


.. _scripts-item-(food)-replaceonrotten:

.. attribute:: ReplaceOnRotten
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-(food)-spice:

.. attribute:: Spice
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Marks this item as a spice, which can be used in the `evolved recipes <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/evolvedrecipe.html>`_ system.


.. _scripts-item-(food)-useforpoison:

.. attribute:: UseForPoison
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``0``

No description provided.


