.. _scripts-evolvedrecipe:

evolvedrecipe
=============

:Soft Override: Unknown

Defines a dynamic recipe where items can be added in as ingredients in multiple steps. This is notably used to define soups, stews or beverages that can accept multiple combination of ingredients. Stats from each `items <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html>`_ are added to the final product.

For an item to be accepted in a specific evolvedrecipe, it needs to have the parameter `EvolvedRecipe <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#item-evolvedrecipe>`_ which lists every evolved recipes it can be used in and in what quantity.

For example:

.. code-block:: zedscripts

   evolvedrecipe Sandwich
   {
       BaseItem = Base.BreadSlices,
       MaxItems = 4,
       ResultItem = Base.Sandwich,
       Name = Make Sandwich,
       CanAddSpicesEmpty = true,
       AddIngredientIfCooked = true,
       Template = Sandwich,
       Cookable = true,
   }

   item Processedcheese
   {
       EvolvedRecipe = Sandwich:5;Burger:5;Hotdog:5;Rice:5;Pasta:5;Bread:5;Omelette:5;Toast:5,
       ...
   }


Hierarchy
---------

This block can be a child of the following blocks:

- :ref:`module <scripts-module>`



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: True


Parameters
----------

.. _scripts-evolvedrecipe-addingredientifcooked:

.. attribute:: AddIngredientIfCooked
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Whenever ingredients can be added even after the item has been cooked.


.. _scripts-evolvedrecipe-addingredientsound:

.. attribute:: AddIngredientSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``AddItemInBeverage``

The `sound <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/sound.html>`_ which will be played when an ingredient is added.

If set to ``AddItemInBeverage``\ , when the `ingredient <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html>`_ has the `tag <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#item-tags>`_ ``base:wetbeverageingredient``\ , the sound will be changed to ``AddWetItemInBeverage`` but if not present, it will changed to ``AddDryItemInBeverage``.


.. _scripts-evolvedrecipe-baseitem:

.. attribute:: BaseItem
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

The `item <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html>`_ which will serve as the base for this recipe, that is the item which will be combined with the ingredients to create the `ResultItem <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/evolvedrecipe.html#resultitem>`_.


.. _scripts-evolvedrecipe-canaddspicesempty:

.. attribute:: CanAddSpicesEmpty
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

If true, the `spices <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#item-spice>`_ can be added to the `BaseItem <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/evolvedrecipe.html#baseitem>`_ directly without any ingredients yet added.


.. _scripts-evolvedrecipe-cookable:

.. attribute:: Cookable
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Allowed values:    ``true``

If this parameter is present, the `ResultItem <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/evolvedrecipe.html#resultitem>`_ will be cookable. Setting it to false will **NOT** make this value false internally, you need to remove the parameter entirely to make it false.


.. _scripts-evolvedrecipe-maxitems:

.. attribute:: MaxItems
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Minimum: ``1``

The maximum number of ingredients which will be used in this recipe. Unique `spices <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#item-spice>`_ on the other hand can be added infinitely.


.. _scripts-evolvedrecipe-minimumwater:

.. attribute:: MinimumWater
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``0.0``

The minimum amount of water which must be present in the `BaseItem <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/evolvedrecipe.html#baseitem>`_ for this recipe to be valid.


.. _scripts-evolvedrecipe-name:

.. attribute:: Name
   :noindex:

:Type: string

The translation key for the name of this recipe which will be retrieved from the `Recipes.json <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#recipes>`_ file.


.. _scripts-evolvedrecipe-resultitem:

.. attribute:: ResultItem
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

No description provided.


.. _scripts-evolvedrecipe-template:

.. attribute:: Template
   :noindex:

:Type: string

Whenever an `item <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html>`_ uses this recipe via the `EvolvedRecipe <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#item-evolvedrecipe>`_ parameter, and links to the recipe of the ``Template``\ , that ingredient will be added to both every evolved recipe with this template value. This allows you to make variants of the same evolved recipe with different containers, for example for beverages, where the same recipe can be used for a cup, a bottle or a jar.


