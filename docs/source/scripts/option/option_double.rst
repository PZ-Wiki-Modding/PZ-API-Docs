.. _scripts-option_double:

option (double)
===============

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

.. _scripts-option-(double)-default:

.. attribute:: default
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`default <scripts-option-default>`.


.. _scripts-option-(double)-max:

.. attribute:: max
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

The maximum value the option can have. Only for integer and double types.


.. _scripts-option-(double)-min:

.. attribute:: min
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

The minimum value the option can have. Only for integer and double types.


.. _scripts-option-(double)-page:

.. attribute:: page
   :noindex:

:Type: translation

The sandbox option to add the option to. Can be a custom page.


.. _scripts-option-(double)-translation:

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


.. _scripts-option-(double)-type:

.. attribute:: type
   :noindex:

:Type: string

:Required: True

:Allowed values:    ``double``

The type of the option.


