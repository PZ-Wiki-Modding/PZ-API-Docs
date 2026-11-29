.. _scripts-item_weapon:

item (weapon)
=============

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

.. _scripts-item-(weapon)-aimingmod:

.. attribute:: AimingMod
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

:Default: ``1.0``

This parameter looks unusued.


.. _scripts-item-(weapon)-aimingperkcritmodifier:

.. attribute:: AimingPerkCritModifier
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

This parameter modifies the `critical chance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-criticalchance>`_ for the `aiming skill <https://pzwiki.net/wiki/Aiming>`_\ :

.. code-block::

   CriticalChance += AimingPerkCritModifier * Aiming level

See also:

- :ref:`CriticalChance <scripts-item-(weapon)-criticalchance>`
- :ref:`AimingPerkHitChanceModifier <scripts-item-(weapon)-aimingperkhitchancemodifier>`
- :ref:`AimingPerkMinAngleModifier <scripts-item-(weapon)-aimingperkminanglemodifier>`


.. _scripts-item-(weapon)-aimingperkhitchancemodifier:

.. attribute:: AimingPerkHitChanceModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

This parameter modifies the `hit chance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-hitchance>`_ for the `aiming skill <https://pzwiki.net/wiki/Aiming>`_\ :

.. code-block::

   HitChance += AimingPerkHitChanceModifier * Aiming level

See also:

- :ref:`HitChance <scripts-item-(weapon)-hitchance>`
- :ref:`AimingPerkCritModifier <scripts-item-(weapon)-aimingperkcritmodifier>`
- :ref:`AimingPerkMinAngleModifier <scripts-item-(weapon)-aimingperkminanglemodifier>`


.. _scripts-item-(weapon)-aimingperkminanglemodifier:

.. attribute:: AimingPerkMinAngleModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

This parameter modifies the `minimum angle <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minangle>`_ for the `aiming skill <https://pzwiki.net/wiki/Aiming>`_. It impacts the minimum angle with the following formula:

.. code-block:: java

   effectiveMinAngle = MinAngle - AimingPerkMinAngleModifier * Aiming level

See also:

- :ref:`MinAngle <scripts-item-(weapon)-minangle>`
- :ref:`AimingPerkCritModifier <scripts-item-(weapon)-aimingperkcritmodifier>`
- :ref:`AimingPerkHitChanceModifier <scripts-item-(weapon)-aimingperkhitchancemodifier>`


.. _scripts-item-(weapon)-aimingperkrangemodifier:

.. attribute:: AimingPerkRangeModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`MaxRange <scripts-item-maxrange>`.


.. _scripts-item-(weapon)-aimingtime:

.. attribute:: Aimingtime
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

`Aimingtime <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingtime>`_ is a stat which is directly applied to a `HandWeapon <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/HandWeapon.html>`_ while `AimingTimeModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingtimemodifier>`_ is applied to `weapon parts <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/WeaponPart.html>`_. The attachments directly add their `AimingTimeModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingtimemodifier>`_ to the aiming delay.

It controls the aim-settling delay, the aiming delay counter that must tick down to 0 before the weapon is "settled". Lower values means faster target reacquisition after each shots. The primary "how snappy does this gun feel" lever for semi-automatic guns. It tick down the aiming via the following formula:

.. code-block:: java

   rate = 0.625 x gameSpeed x (1 + 0.05 x AimingLevel + (Marksman ? 0.1 : 0))

The `marksman <https://pzwiki.net/wiki/Marksman>`_ trait being no longer accessible in the recent versions of the game, the condition involving it will never be reached.

..

   Note:
   This formula might not be fully accurate as `time deltas <https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/GameTime.md>`_ don't appear in the formula.


While ``aimingDelay > 0``\ , both `hit chance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-hitchance>`_ and `critical chance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-criticalchance>`_ take an aim-delay penalty proportional to the remaining delay. The countdown only starts after ``recoilDelay`` has recovered, so high `RecoilDelay <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-recoildelay>`_ directly delays when ``AimingTime`` begins ticking.

On each shots or equip, the aiming delay will be increased or reduced, being impacted by aiming while in a `vehicle <https://pzwiki.net/wiki/Vehicle>`_\ , being reduced by the trait `Dextrous <https://pzwiki.net/wiki/Dextrous>`_ or increased by `All Thumbs <https://pzwiki.net/wiki/All_Thumbs>`_. The following formula is used:

.. code-block:: java

   aimingDelay = AimingTime
           * (Dextrous ? 0.8 : AllThumbs ? 1.2 : 1.0)
           * (in vehicle ? 1.5 : 1.0)

See also:

- :ref:`AimingTimeModifier <scripts-item-(weapon)-aimingtimemodifier>`
- :ref:`RecoilDelay <scripts-item-(weapon)-recoildelay>`
- :ref:`HitChance <scripts-item-(weapon)-hitchance>`
- :ref:`CriticalChance <scripts-item-(weapon)-criticalchance>`


.. _scripts-item-(weapon)-ammobox:

.. attribute:: AmmoBox
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

Used to indicate the type of ammo box associated to the weapon. This is mostly used to spawn this type of ammo box alongside the gun.

See also:

- :ref:`AmmoType <scripts-item-(weapon)-ammotype>`
- :ref:`MaxAmmo <scripts-item-(weapon)-maxammo>`


.. _scripts-item-(weapon)-clicksound:

.. attribute:: ClickSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``Stormy9mmClick``

No description provided.


.. _scripts-item-(weapon)-clipsize:

.. attribute:: ClipSize
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

No description provided.


.. _scripts-item-(weapon)-criticalchance:

.. attribute:: CriticalChance
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``20.0``

`CriticalChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-criticalchance>`_ sets the base critical hit chance of the weapon. The final ``CriticalChance`` value after all applied bonuses and penalties have been applied is compared on a 0-100 roll.

Below is a table listing the different elements which can influence the critical hit chance of a weapon:

.. list-table::
   :header-rows: 1

   * - Element
     - Type
     - Description
     - Formula
   * - `AimingPerkCritModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingperkcritmodifier>`_ and `aiming skill <https://pzwiki.net/wiki/Aiming>`_ of the character
     - Weapon parameter
     - The aiming level of the character impacts the player's critical hit chance by adding the following to the ``CriticalChance`` value.
     - ``CriticalChance += AimingPerkCritModifier * Aiming level``
   * - Sight bonus / penalty
     - Weapon parameter
     - In the formula, ``sightWindowBonus`` refers to the bonus from `MinSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minsightrange>`_ and `MaxSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxsightrange>`_. ``sightlessBonus`` on the other hand is a simpler parameter which uses a distance falloff when there is not active sight. The best path is used for the better result. The aim delay penalty depends on `Aimingtime <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingtime>`_
     - ``CriticalChance += max(sightlessBonus - sightlessAimDelayPenalty, sightWindowBonus - sightWindowAimDelayPenalty)``
   * - Moodles penalty
     - Player condition
     - Being panicked, stressed, tired, drunk or lacking endurance will all negatively impact the ``CriticalChance``.
     - ``CriticalChance -= moodlesPenalty``
   * - Weather penalty
     - Environment
     - Wind, rain, fog, low-light will all negatively impact the ``CriticalChance``.
     - ``CriticalChance -= weatherPenalty``
   * - Movement penalty
     - Player condition
     - The shooter speed and the distance will negatively impact the ``CriticalChance``.
     - ``CriticalChance -= movementPenalty``
   * - `Marksman trait <https://pzwiki.net/wiki/Marksman>`_
     - Player condition
     - This condition can never be reached as the Marksman trait no longer exists.
     - ``CriticalChance += 10``


For PvP targets, the entire formula is bypassed and `StopPower <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-stoppower>`_ is used instead. ``StopPower`` is never used against non-player targets.

.. code-block::

   CriticalChance = StopPower * ( 1 + Aiming level / 15)

``CriticalChance`` sets the floor for unskilled players while ``AimingPerkCritModifier`` rewards more or less the character ability to aim. High modified and low base chance means the weapon is a skill-gated crit machine, making the weapon a sort of "experts" weapon.

See also:

- :ref:`AimingTime <scripts-item-(weapon)-aimingtime>`
- :ref:`RecoilDelay <scripts-item-(weapon)-recoildelay>`
- :ref:`HitChance <scripts-item-(weapon)-hitchance>`
- :ref:`MinSightRange <scripts-item-(weapon)-minsightrange>`
- :ref:`MaxSightRange <scripts-item-(weapon)-maxsightrange>`
- :ref:`StopPower <scripts-item-(weapon)-stoppower>`


.. _scripts-item-(weapon)-cyclicratemultiplier:

.. attribute:: CyclicRateMultiplier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

:Minimum: ``0.0``

Only in ``Auto`` `fire mode <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firemode>`_. Drives the full-auto animation cycle rate via the ``autoShootSpeed`` `animation variable <https://pzwiki.net/wiki/Conditions>`_.

A higher value means more shots per second. In ``Single`` mode this field is ignored and shot speed comes from `RecoilDelay <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-recoildelay>`_ and `Aimingtime <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingtime>`_ instead.

Increase for SMG feel and decrease for heavy LMG feel.


.. _scripts-item-(weapon)-damagecategory:

.. attribute:: DamageCategory
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Defines the type of damage this weapon deals. This is used by the game to apply visual damage to zombies when hit. By default, only one type is available: ``Slash``\ , which will apply slashing visual damage to zombies. These are also impacted by critical hits, providing different results.

This is Lua sided in the ``DamageModelDefinitions`` class so you can easily add custom damage categories and visuals. Here is how the game does it:

.. code-block:: lua

   DamageModelDefinitions.addDefinition = function(texture, bodyPart, damageCategories, criticalHit)
     local damage = {};
     damage.texture = texture;
     damage.bodyPart = bodyPart;
     damage.damageCategories = damageCategories;
     damage.criticalHit = criticalHit;
     table.insert(DamageModelDefinitions.list, damage);
   end

   -- media/lua/shared/Definitions/DamageModelDefinitions.lua
   DamageModelDefinitions.addDefinition("ZedDmg_BELLY_Slash", BodyPartType.Torso_Lower, {"Slash"});
   DamageModelDefinitions.addDefinition("ZedDmg_BELLY_Skin", BodyPartType.Torso_Lower, {"Slash"}, true);

   DamageModelDefinitions.addDefinition("ZedDmg_CHEST_Slash", BodyPartType.Torso_Upper, {"Slash"});
   DamageModelDefinitions.addDefinition("ZedDmg_BELLY_Skin", BodyPartType.Torso_Upper, {"Slash"}, true);

   DamageModelDefinitions.addDefinition("ZedDmg_HEAD_Slash", BodyPartType.Head, {"Slash"});
   DamageModelDefinitions.addDefinition("ZedDmg_HEAD_Skin", BodyPartType.Head, {"Slash"}, true);

This means you could easily add your own type thanks to the ``DamageModelDefinitions.addDefinition`` function. The ``texture`` parameter (i.e. ``ZedDmg_BELLY_Slash``\ ) refers to a `clothingItem XML file <https://pz-wiki-modding.github.io/PZ-API-Docs/xml/clothingitem.html>`_ that defines the clothing information of the texture.

.. code-block:: xml

   <!-- clothing/clothingItems/ZedDmg_BELLY_Skin.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <clothingItem>
     <m_MaleModel></m_MaleModel>
     <m_FemaleModel></m_FemaleModel>
     <m_GUID>0d1e3942-0a8d-4309-956c-c59c0d15eab2</m_GUID>
     <m_Static>false</m_Static>
     <m_AllowRandomHue>false</m_AllowRandomHue>
     <m_AllowRandomTint>false</m_AllowRandomTint>
     <m_AttachBone></m_AttachBone>
     <m_BaseTextures>bodydmg\m_zeddmg_ribsleft</m_BaseTextures>
     <m_BaseTextures>bodydmg\m_zeddmg_ribsright</m_BaseTextures>
   </clothingItem>


.. _scripts-item-(weapon)-damagemakehole:

.. attribute:: DamageMakeHole
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Whenever this weapon will add holes in a zombie's clothing upon hitting them. This is generally set to true for slashing and piercing weapons, but not blunt weapons.


.. _scripts-item-(weapon)-endurancemod:

.. attribute:: EnduranceMod
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

See parameter :ref:`UseEndurance <scripts-item_weapon-useendurance>`.


.. _scripts-item-(weapon)-explosionduration:

.. attribute:: ExplosionDuration
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`ExplosionRange <scripts-item_weapon-explosionrange>`.


.. _scripts-item-(weapon)-explosionpower:

.. attribute:: ExplosionPower
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`ExplosionRange <scripts-item_weapon-explosionrange>`.


.. _scripts-item-(weapon)-explosionrange:

.. attribute:: ExplosionRange
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

`FireStartingChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firestartingchance>`_ out of 100 is a chance of the explosion to set on fire tiles and burn characters in the `ExplosionRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-explosionrange>`_. A value above 100 means the explosion will always set on fire tiles and burn characters, while a value of 0 means it will never set on fire tiles nor burn characters. Each tiles in the explosion range will run the `FireStartingChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firestartingchance>`_ check independently, so a value of 50 means that on average half of the tiles in the explosion range will be set on fire.

If `ExplosionPower <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-explosionpower>`_ is set above 0, the explosion will burn tiles and set fire to them based on the provided `fireStartingChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firestartingchance>`_.

`extraDamage <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-extradamage>`_ is used to add a net bonus damage dealt by the trap.

The damage the trap deals is calculated as follows:

.. code-block::

   damage = random(explosionPower/20, explosionPower/20 * 2) + extraDamage

`SmokeRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-smokerange>`_ sets the range of the smoke effect. Squares in this range also can be set on fire individually based on `FireStartingChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firestartingchance>`_.

`FireRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firerange>`_ will set every tiles in the provided range on fire.

`FireStartingEnergy <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firestartingenergy>`_ is an extra check added on top of all of these whenever a fire is attempted to be started. Will set the energy of the fire which impacts how strong is is. A value of 0 means no fire is started. Vegetation tiles provide a net bonus of 50 in energy to the fire being created. The created fire will have a life expectency between 300 and 600 (unclear on the units).

`ExplosionSound <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-explosionsound>`_ can be used to set the sound played when the explosion happens, while `ExplosionDuration <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-explosionduration>`_ can be used to set the duration of the explosion effect, which is especially useful for smoke bombs.

See also:

- :ref:`ExplosionSound <scripts-item-explosionsound>`
- :ref:`ExtraDamage <scripts-item_weapon-extradamage>`
- :ref:`FireRange <scripts-item_weapon-firerange>`
- :ref:`FireStartingEnergy <scripts-item_weapon-firestartingenergy>`
- :ref:`FireStartingChance <scripts-item_weapon-firestartingchance>`
- :ref:`SmokeRange <scripts-item_weapon-smokerange>`


.. _scripts-item-(weapon)-extradamage:

.. attribute:: extraDamage
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`ExplosionRange <scripts-item_weapon-explosionrange>`.


.. _scripts-item-(weapon)-firemode:

.. attribute:: FireMode
   :noindex:

:Type: string

`FireModePossibilities <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firemodepossibilities>`_ lists the available fire modes of the weapon, and the player can automatically switch between them with the relevant keybind. `FireMode <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-firemode>`_ sets the default fire mode of the weapon, which is the one it will spawn with.

The vanilla fire modes are:


* ``Single``
* ``Auto``

Other values are not supported by the game and will be considered as ``Single``.


.. _scripts-item-(weapon)-firemodepossibilities:

.. attribute:: FireModePossibilities
   :noindex:

:Type: array of string, separator: ``/``

See parameter :ref:`FireMode <scripts-item_weapon-firemode>`.


.. _scripts-item-(weapon)-firerange:

.. attribute:: FireRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`ExplosionRange <scripts-item_weapon-explosionrange>`.


.. _scripts-item-(weapon)-firestartingchance:

.. attribute:: FireStartingChance
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`ExplosionRange <scripts-item_weapon-explosionrange>`.


.. _scripts-item-(weapon)-firestartingenergy:

.. attribute:: FireStartingEnergy
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

No description provided.


.. _scripts-item-(weapon)-hitchance:

.. attribute:: HitChance
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

`HitChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-hitchance>`_ is a stat which is directly applied to a `HandWeapon <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/HandWeapon.html>`_ while `HitChanceModified <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-hitchancemodifier>`_ is applied to `weapon parts <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/WeaponPart.html>`_.

The initial hitchance is determined by the following configuration:

.. code-block::

   HitChance = min(HitChance, CombatConfigKey.MAXIMUM_START_TO_HIT_CHANCE)

`MAXIMUM_START_TO_HIT_CHANCE <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/combat/CombatConfigKey.html#MAXIMUM_START_TO_HIT_CHANCE>`_ is a configuration of the combat system of Project Zomboid. In this case, the default value is ``95.0``\ , which means the initial HitChance cannot be above ``95.0``.

Below is a table listing the different elements which can influence the hit chance of a weapon:

.. list-table::
   :header-rows: 1

   * - Element
     - Type
     - Description
     - Formula
   * - `AimingPerkHitChanceModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingperkhitchancemodifier>`_ and `aiming skill <https://pzwiki.net/wiki/Aiming>`_ of the character
     - Weapon parameter
     - The aiming level of the character impacts the player's hit chance.
     - ``HitChance += AimingPerkHitChanceModifier * Aiming level``
   * - Sight bonus / penalty
     - Weapon parameter
     - In the formula, ``sightWindowBonus`` refers to the bonus from `MinSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minsightrange>`_ and `MaxSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxsightrange>`_. ``sightlessBonus`` on the other hand is a simpler parameter which uses a distance falloff when there is not active sight. The best path is used for the better result.
     - ``HitChance += max(sightlessBonus - sightlessAimDelayPenalty, sightWindowBonus - sightWindowAimDelayPenalty)``
   * - Moodles penalty
     - Player condition
     - Being panicked, stressed, tired, drunk or lacking endurance will all negatively impact the ``HitChance``.
     - ``HitChance -= moodlesPenalty``
   * - Weather penalty
     - Environment
     - Wind, rain, fog, low-light will all negatively impact the ``HitChance``.
     - ``HitChance -= weatherPenalty``
   * - Movement penalty
     - Player condition
     - The shooter speed and the distance will negatively impact the ``HitChance``.
     - ``HitChance -= movementPenalty``
   * - Arm pain penalty
     - Player condition
     - The character's level of `pain <https://pzwiki.net/wiki/Pain>`_ will impact its aiming.
     - ``HitChance -= armPainPenalty``
   * - Headgear vision penalty
     - Player condition
     - Headgear will impact aiming, if the relevant sandbox option is enabled.
     - ``HitChance -= headgearVisionPenalty``


The final obtained value of ``HitChance`` is clamped against the `MINIMUM_TO_HIT_CHANCE <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/combat/CombatConfigKey.html#MINIMUM_TO_HIT_CHANCE>`_ and `MAXIMUM_TO_HIT_CHANCE <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/combat/CombatConfigKey.html#MAXIMUM_TO_HIT_CHANCE>`_\ , both respectively equal to ``5.0`` and ``100.0`` by default.

At point-blank range, all combined penalties are scaled toward zero, so close shots are always more forgiving. The `HitChance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-hitchance>`_ parameter will set the floor for all players while `AimingPerkHitChanceModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingperkhitchancemodifier>`_ will increase accuracy with the level of aiming of the player. Low base and high modifier makes the gun terrible while unskilled but excellent with investment in aiming.

See also:

- :ref:`AimingPerkHitChanceModifier <scripts-item-(weapon)-aimingperkhitchancemodifier>`


.. _scripts-item-(weapon)-hitfloorsound:

.. attribute:: HitFloorSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``BatOnFloor``

Defines the sound that plays when hitting the floor with the weapon.


.. _scripts-item-(weapon)-hitsound:

.. attribute:: HitSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``BaseballBatHit``

Defines the sound that plays when hitting a zombie with the weapon. To have no sound play, set the value to ``null``.


.. _scripts-item-(weapon)-idleanim:

.. attribute:: IdleAnim
   :noindex:

:Type: string

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

:Default: ``Idle``

This parameter looks unused.

See also:

- :ref:`RunAnim <scripts-item-(weapon)-runanim>`


.. _scripts-item-(weapon)-isaimedfirearm:

.. attribute:: IsAimedFirearm
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

`IsAimedFirearm <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-isaimedfirearm>`_ enables the entire aimed-firearm subsystem: ballistics controller, reticle, muzzle flash, firearm-specific condition handling and ballistics-base target detection. Without it the weapon falls back to melee sweep logic.

Set to ``true`` for any normal gun. Distinct from `Ranged <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-ranged>`_ which marks the item as a ranged weapon for the animations `conditions <https://pzwiki.net/wiki/Conditions>`_.


.. _scripts-item-(weapon)-isaimedhandweapon:

.. attribute:: IsAimedHandWeapon
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

No description provided.


.. _scripts-item-(weapon)-jamgunchance:

.. attribute:: JamGunChance
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

Base probability of a jam on each trigger pull. Final jam roml also scales with the sandbox jam multiplier, current gun condition (lower condition = higher jam chance), and low Aiming/Strength.

``JamGunChance = 1`` is already low. Setting it to ``0`` basically disables jams from this weapon. Higher values makes the gun unreliable and punishes neglecting the gun or unskilled use.


.. _scripts-item-(weapon)-magazinetype:

.. attribute:: MagazineType
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

Used to set the magazine item the gun uses. If not provided, then the gun doesn't use a magazine item and loads rounds individually. `MaxAmmo <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxammo>`_ is used to set the capacity of either the magazine item or the gun.

See also:

- :ref:`AmmoType <scripts-item-(weapon)-ammotype>`
- :ref:`MaxAmmo <scripts-item-(weapon)-maxammo>`
- :ref:`AmmoBox <scripts-item-(weapon)-ammobox>`
- :ref:`WeaponReloadType <scripts-item-(weapon)-weaponreloadtype>`


.. _scripts-item-(weapon)-maxhitcount:

.. attribute:: MaxHitcount
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1000``

`MaxHitcount <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxhitcount>`_ sets the maximum number of targets the weapon can hit with one attack. For ranged weapons, it will determine how many targets a single shot can hit. For melee weapons, a single swing can hit multiple targets if the relevant sandbox option allows it (Weapon Multi-Hit).

When `PiercingBullets <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-piercingbullets>`_ is ``true``\ , a shot continues past the first target and registers on collinear targets behind it. Each subsequent pierced target receives reduced damage (\ ``damage / PIERCING_BULLET_DAMAGE_REDUCTION``\ ). Targets must be within approximatively 1 degree of each other in angle to qualify.

Keep ``MaxHitcount`` to 1 for a standard rifle, and set it to 2 with `PiercingBullets <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-piercingbullets>`_ to have AP rounds behavior (M16A2 for example).


.. _scripts-item-(weapon)-maxsightrange:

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


.. _scripts-item-(weapon)-minangle:

.. attribute:: MinAngle
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

For `IsAimedFirearm <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-isaimedfirearm>`_ set to ``true``\ , the ballistics controller handles target detection and does not use `MinAngle <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minangle>`_ in the ranged hit-chance formula. These serve one narrow purpose: the ``isMeleeTargetTooCloseToShoot()`` check, detecting if a target is so close it should trigger a melee strike instead of a shot.

``MinAngle`` is a dot-product threshold (-1 to 1). Values near 1.0 mean the target must be almost directly in front to trigger the melee-swap check, while lower values widen the angle.

`AimingPerkMinAngleModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-aimingperkminanglemodifier>`_ is parsed and stored and impacts the minimum angle with the following formula:

.. code-block:: java

   effectiveMinAngle = MinAngle - AimingPerkMinAngleModifier * Aiming level

See also:

- :ref:`AimingPerkMinAngleModifier <scripts-item-(weapon)-aimingperkminanglemodifier>`


.. _scripts-item-(weapon)-minsightrange:

.. attribute:: MinSightRange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`MaxSightRange <scripts-item_weapon-maxsightrange>`.


.. _scripts-item-(weapon)-physicsobject:

.. attribute:: PhysicsObject
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

Provides another item (or itself) as a throwable object. When used, the item will be thrown instead of used as an actual in hands weapon.


.. _scripts-item-(weapon)-piercingbullets:

.. attribute:: PiercingBullets
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

See parameter :ref:`MaxHitcount <scripts-item_weapon-maxhitcount>`.


.. _scripts-item-(weapon)-projectilecount:

.. attribute:: Projectilecount
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1``

Only active when the weapon is ranged and has `RangeFalloff <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-rangefalloff>`_ set to ``true``. In that mode, the ballistics controller generates multiple spread projectiles. The field is never read when `RangeFalloff <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-rangefalloff>`_ is ``false``.

Inert for standard rifles. Required only for shotgun-style spread.


.. _scripts-item-(weapon)-projectilespread:

.. attribute:: ProjectileSpread
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

Projectile spread seems to be mostly a visual effect and doesn't affect the actual hit chance of the weapon. The spread will be calculated following a formula close to the following:

.. code-block::

   spread = ProjectileSpread * 10 degrees +/- 2 degrees

With the ``spread`` value being the total cone angle of the projectiles.


.. _scripts-item-(weapon)-pushbackmod:

.. attribute:: PushBackMod
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

Scales the magnitude of the hit-reaction push applied to the target character. A higher value will increase the time the target is staggered. It will also impact the spread of blood.

Higher gives a more weighty, impactful feel.


.. _scripts-item-(weapon)-ranged:

.. attribute:: Ranged
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

See parameter :ref:`IsAimedFirearm <scripts-item_weapon-isaimedfirearm>`.


.. _scripts-item-(weapon)-rangefalloff:

.. attribute:: RangeFalloff
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

No description provided.


.. _scripts-item-(weapon)-recoildelay:

.. attribute:: RecoilDelay
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

`RecoilDelay <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-recoildelay>`_ is a stat which is directly applied to a `HandWeapon <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/HandWeapon.html>`_ while `AimingTimeModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-recoildelaymodifier>`_ is applied to `weapon parts <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/WeaponPart.html>`_. Weapon attachments will add or subtract from `RecoilDelay <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-recoildelay>`_ directly.

Controls how long post-shot recovery takes before aim settling can begin. High values means the gun has a huge kick and forces a pause. Lower values is a flat, fast and snappy gun. `Strength <https://pzwiki.net/wiki/Strength>`_ and `aiming <https://pzwiki.net/wiki/Aiming>`_ will both reduce the recoil delay. Holding the gun one-handed will negatively impact the recoil handling. The following formula is used:

.. code-block:: java

   effectiveDelay = RecoilDelay
                 * (1 - AimingLevel / 40)
                 * (1 - (StrengthLevel * 2 - 10) / 40)
                 * (one-handed penalty: * 1.3 if primary hand only, secondary empty)

Aim countdown starts when the recoil delay counter is less than ``effectiveDelay * AimingLevel / 30``. Higher aiming also lets aim recovery start earlier in the recoil window.

See also:

- :ref:`RecoilDelayModifier <scripts-item-(weapon)-recoildelaymodifier>`
- :ref:`AimingTime <scripts-item-(weapon)-aimingtime>`
- :ref:`HitChance <scripts-item-(weapon)-hitchance>`


.. _scripts-item-(weapon)-runanim:

.. attribute:: RunAnim
   :noindex:

:Type: string

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

:Default: ``Run``

This parameter looks unused.

See also:

- :ref:`IdleAnim <scripts-item-(weapon)-idleanim>`


.. _scripts-item-(weapon)-shellfallsound:

.. attribute:: ShellFallSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-(weapon)-stoppower:

.. attribute:: StopPower
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``5.0``

See parameter :ref:`CriticalChance <scripts-item_weapon-criticalchance>`.


.. _scripts-item-(weapon)-swingsound:

.. attribute:: SwingSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``BaseballBatSwing``

No description provided.


.. _scripts-item-(weapon)-twohandweapon:

.. attribute:: TwoHandWeapon
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

`TwoHandWeapon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-twohandweapon>`_ marks the weapon as a two-handed weapon. `RecoilDelay <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-recoildelay>`_ gets a x1.3 penalty when the weapon is held one-handed instead of two handed. `RequiresEquippedBothHands <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-requiresequippedbothhands>`_ enforces the equip restriction in the context menu.


.. _scripts-item-(weapon)-useendurance:

.. attribute:: UseEndurance
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

If ``true``\ , the weapon will consume stamina on use based on the weapon `weight <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-weight>`_\ , `EnduranceMod <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-endurancemod>`_\ , fatigue modifiers and traits.

For guns, it is preferable to keep this as ``False``.


.. _scripts-item-(weapon)-weaponreloadtype:

.. attribute:: WeaponReloadType
   :noindex:

:Type: string

:Default: ``handgun``

Used to select the reload workflow of the gun. Notably affects rack-after-shot, insertion style and animations. The provided value references the `variable condition <https://pz-wiki-modding.github.io/PZ-API-Docs/xml/animnode.html#m-conditions>`_ ``WeaponReloadType`` in `AnimNodes <https://pzwiki.net/wiki/AnimNodes>`_. The game has the following values available by default:


* ``handgun``
* ``shotgun``
* ``boltactionnomag``
* ``boltaction``
* ``revolver``
* ``doublebarrelshotgun``
* ``doublebarrelshotgunsawn``

A custom ``WeaponReloadType`` cannot be defined due to them being hardcoded in the game's Java via an `enum <https://albion.codeberg.page/PZ-JavaDocs/zombie/scripting/objects/WeaponReloadType.html>`_. You can read more about it `here <https://discord.com/channels/136501320340209664/1476602902607954043/1492110660858024026>`_.

See also:

- :ref:`AmmoType <scripts-item-(weapon)-ammotype>`
- :ref:`MagazineType <scripts-item-(weapon)-magazinetype>`


