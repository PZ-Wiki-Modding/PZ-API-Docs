.. _scripts-option_integer:

option (integer)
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

.. _scripts-option-(integer)-default:

.. attribute:: default
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`default <scripts-option-default>`.


.. _scripts-option-(integer)-max:

.. attribute:: max
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

The maximum value the option can have. Only for integer and double types.


.. _scripts-option-(integer)-min:

.. attribute:: min
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

The minimum value the option can have. Only for integer and double types.


.. _scripts-option-(integer)-page:

.. attribute:: page
   :noindex:

:Type: translation

The sandbox option to add the option to. Can be a custom page.


.. _scripts-option-(integer)-translation:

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


.. _scripts-option-(integer)-type:

.. attribute:: type
   :noindex:

:Type: string

:Required: True

:Allowed values:    ``integer``

The type of the option.


