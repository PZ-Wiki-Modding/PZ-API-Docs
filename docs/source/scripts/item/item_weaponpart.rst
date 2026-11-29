.. _scripts-item_weaponpart:

item (weaponpart)
=================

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

.. _scripts-item-(weaponpart)-aimingtimemodifier:

.. attribute:: AimingTimeModifier
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`AimingTime <scripts-item_weapon-aimingtime>`.

See also:

- :ref:`AimingTime <scripts-item-(weaponpart)-aimingtime>`
- :ref:`RecoilDelay <scripts-item-(weaponpart)-recoildelay>`
- :ref:`HitChance <scripts-item-(weaponpart)-hitchance>`
- :ref:`CriticalChance <scripts-item-(weaponpart)-criticalchance>`


.. _scripts-item-(weaponpart)-canattach:

.. attribute:: CanAttach
   :noindex:

:Type: callback

`CanAttach <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-canattach>`_ and `CanDetach <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-candetach>`_ are used to define whenever a `WeaponPart <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_ can be respectively attached or detached to and from a `HandWeapon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_.

`OnAttach <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-onattach>`_ and `OnDetach <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-ondetach>`_ are used to define a callback function which will be called when the weapon part is attached or detached from the weapon.


.. _scripts-item-(weaponpart)-candetach:

.. attribute:: CanDetach
   :noindex:

:Type: callback

See parameter :ref:`CanAttach <scripts-item_weaponpart-canattach>`.


.. _scripts-item-(weaponpart)-clipsizemodifier:

.. attribute:: ClipSizeModifier
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

No description provided.


.. _scripts-item-(weaponpart)-damagemodifier:

.. attribute:: DamageModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`MaxDamage <scripts-item-maxdamage>`.


.. _scripts-item-(weaponpart)-hitchancemodifier:

.. attribute:: HitChanceModifier
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`HitChance <scripts-item_weapon-hitchance>`.


.. _scripts-item-(weaponpart)-maxrangemodifier:

.. attribute:: MaxRangeModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`MaxRange <scripts-item-maxrange>`.


.. _scripts-item-(weaponpart)-maxsightrange:

.. attribute:: MaxSightRange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

`MinSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minsightrange>`_ and `MaxSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxsightrange>`_ define the optimal sight window, to be more specific, the distance band where hits and critical hits bonuses peak.

The `aiming skill <https://pzwiki.net/wiki/Aiming>`_ and `eagle eyed <https://pzwiki.net/wiki/Eagle_Eyed>`_ will impact these values:

.. code-block::

   effectiveMin = MinSightRange x (1 - AimingLevel / 30)
   effectiveMax = MaxSightRange x (1 + AimingLevel / 30) x (EagleEyed ? 1.2 : 1.0)

At aiming 10, the minimum shrinks by 33% and the max grows by 33%, which widens the window significantly. When the trait `Short Sighted <https://pzwiki.net/wiki/Short_Sighted>`_ is present and the character doesn't wear glasses, the ``effectiveMax`` equals ``effectiveMin``\ , making the entire bonus window disappear.

Inside the the ``effectiveMin`` and ``effectiveMax`` window, the bonus follows a `Gaussian <https://en.wikipedia.org/wiki/Bell-shaped_function>`_ with the bonus peaking at the midpoint. Aim-delay penalty is also reduced inside the window.

Below ``effectiveMin``\ , a small linear penalty is applied as the gun is not suited for point-blank. Above ``effectiveMax``\ , a growing quadratic penalty is applied, the bonus degrades rapidly past the edge.

A CQC gun should have a low `MaxSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxsightrange>`_ while a marksman riffle should have a high `MinSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minsightrange>`_ with a wide window.


.. _scripts-item-(weaponpart)-minsightrange:

.. attribute:: MinSightRange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`MaxSightRange <scripts-item_weapon-maxsightrange>`.


.. _scripts-item-(weaponpart)-mounton:

.. attribute:: MountOn
   :noindex:

:Type: array of string, separator: ``;``

No description provided.


.. _scripts-item-(weaponpart)-onattach:

.. attribute:: OnAttach
   :noindex:

:Type: callback

See parameter :ref:`CanAttach <scripts-item_weaponpart-canattach>`.


.. _scripts-item-(weaponpart)-ondetach:

.. attribute:: OnDetach
   :noindex:

:Type: callback

See parameter :ref:`CanAttach <scripts-item_weaponpart-canattach>`.


.. _scripts-item-(weaponpart)-parttype:

.. attribute:: PartType
   :noindex:

:Type: string

Marks the `WeaponPart <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_ as a specific type of part. For proper tooltip of your weapon part, you need to either use one of the existing parts or use a custom part type but provide a translation entry inside `Tooltip.json <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#tooltip>`_ as ``Tooltip_weapon_`` followed by that part type value. For example, if you set ``PartType = customPart``\ , you need to provide a translation entry as ``Tooltip_weapon_customPart`` with the name of your part.

Here are the available part types in the base game:


* RecoilPad
* Clip
* Canon
* Scope
* Sling
* Stock

There are also some indirect part types. If the item has the `TorchCone <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-torchcone>`_ parameter, that part will be valid as a torch attachment. If it has the `tag <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtag>`_ ``base:optics``\ , it will be valid as an optics attachment.

Technically, there are other ``Tooltip_weapon_`` combination than the ones listed above, but they are not used as part types, but due to them sharing the same translation entry format, they can technically be used as a part type. It means these should not be used as part types, as you'd have to overwrite their translation entries which could brake the translation of the base game:


* Condition
* HandleCondition
* HeadCondition
* Sharpness
* Repaired
* Damage
* Unusable_at_max_exertion
* Ammo
* AmmoCount
* Range
* Type
* CanBeMountOn
* Jammed
* NoRoundChambered
* SpentRoundChambered
* SpentRounds
* ContainsClip
* NoClip
* NoMaintenanceXp


.. _scripts-item-(weaponpart)-projectilespreadmodifier:

.. attribute:: ProjectileSpreadModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

No description provided.


.. _scripts-item-(weaponpart)-recoildelaymodifier:

.. attribute:: RecoilDelayModifier
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`RecoilDelay <scripts-item_weapon-recoildelay>`.

See also:

- :ref:`RecoilDelay <scripts-item-(weaponpart)-recoildelay>`
- :ref:`AimingTime <scripts-item-(weaponpart)-aimingtime>`
- :ref:`AimingTimeModifier <scripts-item-(weaponpart)-aimingtimemodifier>`
- :ref:`HitChance <scripts-item-(weaponpart)-hitchance>`


.. _scripts-item-(weaponpart)-reloadtimemodifier:

.. attribute:: ReloadTimeModifier
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

No description provided.


.. _scripts-item-(weaponpart)-weightmodifier:

.. attribute:: WeightModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

No description provided.


