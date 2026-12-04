.. _scripts-option_boolean:

option (boolean)
================

:Soft Override: Unknown

:Is Variant of: :ref:`option <scripts-option>`

Defines a custom sandbox option for a mod. You can find more information about sandbox options `here <https://pzwiki.net/wiki/Sandbox_options>`_.


Hierarchy
---------

This block can be a child of the following blocks:

- ``root_SandboxOptions``



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False


Parameters
----------

.. _scripts-option-(boolean)-default:

.. attribute:: default
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

See parameter :ref:`default <scripts-option-default>`.


.. _scripts-option-(boolean)-page:

.. attribute:: page
   :noindex:

:Type: translation

The sandbox option to add the option to. Can be a custom page.


.. _scripts-option-(boolean)-translation:

.. attribute:: translation
   :noindex:

:Type: translation

The translation key for the option's name. The translation key in the `Sandbox <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#sandbox>`_ translation file should have the prefix ``Sandbox_``.

For example, with the translation parameter as such:

.. code-block:: zedscripts

   translation = MyMod_MyOption,

The translation key in the Sandbox translation file should be:

.. code-block:: json

   "Sandbox_MyMod_MyOption": "My Option"


.. _scripts-option-(boolean)-type:

.. attribute:: type
   :noindex:

:Type: string

:Required: True

:Allowed values:    ``boolean``

The type of the option.


