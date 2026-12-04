.. _scripts-component_craftrecipe:

component CraftRecipe
=====================

:Soft Override: Unknown

:Is Variant of: :ref:`component <scripts-component>`

No description provided.


Hierarchy
---------

This block can be a child of the following blocks:

- :ref:`entity <scripts-entity>`

This block requires these following children to be valid:

- :ref:`inputs <scripts-inputs>`


ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False

:Allowed ID:    ``ContextMenuConfig`` | ``CraftBenchSounds`` | ``CraftBench`` | ``CraftRecipe`` | ``DryingCraftLogic`` | ``Durability`` | ``FluidContainer`` | ``Resources`` | ``SpriteConfig`` | ``SpriteOverlayConfig`` | ``UiConfig`` | ``WallCoveringConfig``


Parameters
----------

.. _scripts-component-craftrecipe-category:

.. attribute:: category
   :noindex:

:Type: translation

:Default: ``Miscellaneous``

The category under which the recipe will be listed in the crafting menu. Helps to organize and identify recipes in crafting menu. Your category should have a key with the suffix ``IGUI_CraftingCategories_`` in the `IG_UI.json <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#ig-ui>`_ translation file to be properly displayed in the crafting menu. For example:

.. code-block:: zedscripts

   category = MyCategory,

And in the translation file:

.. code-block:: json

   {
     "IGUI_CraftingCategories_MyCategory": "My Category"
   }


.. _scripts-component-craftrecipe-needtobelearn:

.. attribute:: NeedToBeLearn
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Whether the recipe needs to be learned before it can be crafted.


.. _scripts-component-craftrecipe-onaddtomenu:

.. attribute:: OnAddToMenu
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-component-craftrecipe-oncreate:

.. attribute:: OnCreate
   :noindex:

:Type: callback

Various callback functions can be added to a recipe to trigger at specific moments during the crafting process:


* `OnCreate <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html#oncreate>`_ is called when the crafting recipe is finished.
* `OnTest <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html#ontest>`_ is called to verify if the item can be used in the recipe.
* `OnFailed <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html#onfailed>`_ is called when the crafting recipe fails or is canceled.
* `OnUpdate <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html#onupdate>`_ is called every tick while the recipe is being crafted.

The callback needs to be a Lua function defined as a `global function <https://pzwiki.net/wiki/Lua_(language)#Local_and_global>`_\ , which can also be stored in a global table. The vanilla game OnCreate's are stored in the `Java <https://pzwiki.net/wiki/Java>`_.

For example, for `OnCreate <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html#oncreate>`_ you should have the following structure:

.. code-block:: lua

   ---@param craftRecipeData CraftRecipeData
   ---@param character IsoGameCharacter
   function MyOnCreateFunction(craftRecipeData, character)
       -- your custom code here
   end

The ``craftRecipeData`` is a `java object <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/entity/components/crafting/recipe/CraftRecipeData.html>`_ that contains the data of the crafting recipe. The ``character`` is the player character who is crafting the recipe.

For `OnTest <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html#ontest>`_ you should have the following structure:

.. code-block:: lua

   ---@param item InventoryItem
   ---@param character IsoGameCharacter
   ---@return boolean logicTestResult
   function MyOnTestFunction(item, character)
       -- your custom code here
       return logicTestResult  -- based on your logic test above
   end


.. _scripts-component-craftrecipe-skillrequired:

.. attribute:: SkillRequired
   :noindex:

:Type: object (:abbr:`key-value types (Key-value association typings type1->type2. For example: 'string:float' is marked as 'string->float'.)`: string->integer, :abbr:`kv separator (Key-value separator between type1 and type2. For example: 'type1:type2', the kv separator is ':'.)`: ':', :abbr:`pairs separator (Pairs separator between key-value pairs. For example: 'type1:type2;type1:type2', the pairs separator is ';'.)`: ';')

Specifies the skill level required to perform this crafting action. It should be formatted this way:

.. code-block:: zedscripts

   /* a single skill */
   skillRequired = <skill name>:<level>,

   /* multiple skills */
   skillRequired = <skill1 name>:<level>;<skill2 name>:<level>,

For the list of available skills, see the `wiki <https://pzwiki.net/wiki/CraftRecipe#Available_skills>`_.

For example:

.. code-block:: zedscripts

   skillRequired = Blacksmith:3;Tailoring:2,


.. _scripts-component-craftrecipe-tags:

.. attribute:: tags
   :noindex:

:Type: array of string, separator: ``;``

:Required: True

Specifies specific conditions which need to be respected to craft this item. At least one crafting bench tag is necessary for the craft to be recognized, such as ``AnySurfaceCraft``. The syntax is as follows:

.. code-block:: zedscripts

   /* single tag */
   Tags = tag1,

   /* multiple tags */
   Tags = tag1;tag2;...,

For example:

.. code-block:: zedscripts

   Tags = InHandCraft;CanAlwaysBeResearched,

A crafting bench tag can be created by adding a `component CraftBench <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/component/component-craftbench.html>`_ to an `entity <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/entity.html>`_ script, which can then be used in this tags parameter.

You can find a list of tags available on the `wiki <https://pzwiki.net/wiki/CraftRecipe#List_of_tags>`_.


.. _scripts-component-craftrecipe-time:

.. attribute:: time
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``50``

The time it takes to craft the item, not using a specific unit of time so refer to the vanilla recipes to get an idea of what value to use.


.. _scripts-component-craftrecipe-timedaction:

.. attribute:: timedAction
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`timedAction <scripts-timedaction>`, with :ref:`scripts-module`

Refers to a timed action script block to trigger during the crafting process, for animations and/or sounds but also the calories burned and body heat generation.


.. _scripts-component-craftrecipe-tooltip:

.. attribute:: Tooltip
   :noindex:

:Type: translation

Description of the crafting which is shown in the crafting menu. The value needs be a key in the `Tooltip.json <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#tooltip>`_ translation file. For example:

.. code-block:: zedscripts

   Tooltip = MyTooltipKey,

And in the translation file:

.. code-block:: json

   {
     "MyTooltipKey": "This is my tooltip description."
   }


.. _scripts-component-craftrecipe-xpaward:

.. attribute:: xpAward
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Specifies the experience points awarded for crafting this item. The parameter should be formatted this way:

.. code-block:: zedscripts

   /* a single skill */
   xpAward = <skill name>:<xp amount>,

   /* multiple skills */
   xpAward = <skill1 name>:<xp amount>;<skill2 name>:<xp amount>,format

For the list of available skills, see the `wiki <https://pzwiki.net/wiki/CraftRecipe#Available_skills>`_.

For example:

.. code-block:: zedscripts

   xpAward = Blacksmith:10;Tailoring:5,


