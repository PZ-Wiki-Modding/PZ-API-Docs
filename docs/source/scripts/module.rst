.. _scripts-module:

module
======

:Soft Override: Unknown

A module serves as a namespace for your scripts and is the barebone for most scripts you will create in your mod. The game's namespace is ``Base``\ , and while you can insert in it, it is recommended to use your own module for your mod's scripts to avoid conflicts with the game and other mods.

To define a module, you need to create a block as follows, by changing the ID to a unique name for your mods:

.. code-block:: zedscripts

   module yourID
   {
     ...
   }

Most scripts that are defined in a module will need to be refered to by their 'full type', that is ``module.id``\ , but this is a bit inconsistent as some places where a script block needs to be refered to require no module reference. For example, for an item, you can refer to it by its full type ``yourModule.yourItemID``.


Hierarchy
---------

This block can be a child of the following blocks:

- ``root_scripts``

This block can have the following child blocks:

- :ref:`animation <scripts-animation>`
- ``animationsmesh``
- :ref:`character_profession_definition <scripts-character_profession_definition>`
- :ref:`character_trait_definition <scripts-character_trait_definition>`
- :ref:`clock <scripts-clock>`
- ``craftrecipe``
- :ref:`energy <scripts-energy>`
- :ref:`entity <scripts-entity>`
- :ref:`evolvedrecipe <scripts-evolvedrecipe>`
- :ref:`fixing <scripts-fixing>`
- :ref:`fluid <scripts-fluid>`
- :ref:`imports <scripts-imports>`
- :ref:`item <scripts-item>`
- :ref:`mannequin <scripts-mannequin>`
- :ref:`model <scripts-model>`
- ``physicshitreaction``
- ``physicsshape``
- :ref:`ragdoll <scripts-ragdoll>`
- :ref:`sound <scripts-sound>`
- ``soundtimeline``
- :ref:`template <scripts-template>`
- ``timedaction``
- :ref:`vehicle <scripts-vehicle>`
- ``vehicleenginerpm``
- ``xuiskin``



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False


Parameters
----------

This block has no parameters.

