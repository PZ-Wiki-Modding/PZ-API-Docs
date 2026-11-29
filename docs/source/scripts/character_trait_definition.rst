.. _scripts-character_trait_definition:

character_trait_definition
==========================

:Soft Override: Unknown

Defines a character trait.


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

.. _scripts-character_trait_definition-charactertrait:

.. attribute:: CharacterTrait
   :noindex:

:Type: string

:Required: True

The registries trait definition ID to link to. see the wiki page about `registries <https://pzwiki.net/wiki/Registries>`_ for more information.


.. _scripts-character_trait_definition-cost:

.. attribute:: Cost
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Required: True

The cost of the trait when selecting a character. Negative values give points, positive values take points.


.. _scripts-character_trait_definition-disabledinmultiplayer:

.. attribute:: DisabledInMultiplayer
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Deprecated: replaced_by=None description='This parameter is no longer used and now has no effect.' version=None

:Required: True

Previously was used to mark traits as disabled in multiplayer, but is now deprecated and has no effect.


.. _scripts-character_trait_definition-grantedrecipes:

.. attribute:: GrantedRecipes
   :noindex:

:Type: array of block, separator: ``;``

A list of `craftRecipe <https://pzwiki.net/wiki/CraftRecipe>`_ IDs that are granted to the character when this trait is selected.


.. _scripts-character_trait_definition-isprofessiontrait:

.. attribute:: IsProfessionTrait
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Required: True

Defines whenever the trait is a profession trait or not, meaning it will only be available when selecting a profession.


.. _scripts-character_trait_definition-mutuallyexclusivetraits:

.. attribute:: MutuallyExclusiveTraits
   :noindex:

:Type: array of string, separator: ``;``

A list of trait IDs that are mutually exclusive with this trait. If one is selected, the others cannot be selected.


.. _scripts-character_trait_definition-texture:

.. attribute:: Texture
   :noindex:

:Type: string

The path to the trait's icon texture. This should be a .png file located in the textures folder of your mod.


.. _scripts-character_trait_definition-uidescription:

.. attribute:: UIDescription
   :noindex:

:Type: translation

:Required: True

The translation key for the trait's description. The translation key needs to be in the UI translation file. See the wiki page about `translations <https://pzwiki.net/wiki/Translations>`_ for more information.


.. _scripts-character_trait_definition-uiname:

.. attribute:: UIName
   :noindex:

:Type: translation

:Required: True

The translation key for the trait's name. The translation key needs to be in the UI translation file. See the wiki page about `translations <https://pzwiki.net/wiki/Translations>`_ for more information.


.. _scripts-character_trait_definition-xpboosts:

.. attribute:: XPBoosts
   :noindex:

:Type: object (:abbr:`key-value types (Key-value association typings type1->type2. For example: 'string:float' is marked as 'string->float'.)`: string->integer, :abbr:`kv separator (Key-value separator between type1 and type2. For example: 'type1:type2', the kv separator is ':'.)`: '=', :abbr:`pairs separator (Pairs separator between key-value pairs. For example: 'type1:type2;type1:type2', the pairs separator is ';'.)`: ';')

A list of experience boosts granted by this trait. Each entry should contain a skill name and the corresponding boost amount.

For example:

.. code-block:: zedscripts

   XPBoosts = Axe=1;Blunt=1,


