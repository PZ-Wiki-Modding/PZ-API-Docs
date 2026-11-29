.. _scripts-item:

item
====

:Soft Override: True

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

This block can have the following child blocks:

- :ref:`component <scripts-component>`



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False


Variants
--------

This block has variants, that is blocks that will have different behavior from this block under certain conditions.

Root Files
----------

.. toctree::
   :maxdepth: 3
   :titlesonly:

   scripts/root_files


Table of Contents
-----------------

.. toctree::
   :maxdepth: 3
   :titlesonly:



Parameters
----------

.. _scripts-item-acceptitemfunction:

.. attribute:: AcceptItemFunction
   :noindex:

:Type: callback

No description provided.


.. _scripts-item-activateditem:

.. attribute:: ActivatedItem
   :noindex:

:Type: string

No description provided.


.. _scripts-item-aimreleasesound:

.. attribute:: AimReleaseSound
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-alcoholic:

.. attribute:: Alcoholic
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-alcoholpower:

.. attribute:: AlcoholPower
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-alwaysknockdown:

.. attribute:: AlwaysKnockdown
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-alwayswelcomegift:

.. attribute:: AlwaysWelcomeGift
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

It was found that this parameter does nothing.


.. _scripts-item-ammotype:

.. attribute:: AmmoType
   :noindex:

:Type: string

`AmmoType <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-ammotype>`_ indicates what ammo is consumed when shooting, but it also determines tracer and hit-reaction sound lookups. The value needs to reference the `registries <https://pzwiki.net/wiki/Registries>`_ entry of the ammo you want to use.

Here is a list of some of the ammo types available in the vanilla game:


* ``base:bullets_3030``
* ``base:bullets_308``
* ``base:bullets_357``
* ``base:bullets_38``
* ``base:bullets_44``
* ``base:bullets_45``
* ``base:bullets_556``
* ``base:bullets_9mm``
* ``base:cap_gun_cap``
* ``base:shotgun_shells``

See also:

- :ref:`MagazineType <scripts-item-magazinetype>`
- :ref:`MaxAmmo <scripts-item-maxammo>`
- :ref:`WeaponReloadType <scripts-item-weaponreloadtype>`
- :ref:`AmmoBox <scripts-item-ammobox>`


.. _scripts-item-anglefalloff:

.. attribute:: AngleFalloff
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-animalfeedtype:

.. attribute:: AnimalFeedType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-attachmentreplacement:

.. attribute:: AttachmentReplacement
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-attachmentsprovided:

.. attribute:: AttachmentsProvided
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-attachmenttype:

.. attribute:: AttachmentType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Used to indicate where the item can be attached on the hotbar. The following values are commonly used in the base game:


* Bedroll
* BigBlade
* BigWeapon
* Guitar
* GuitarAcoustic
* Hammer
* Holster
* HolsterSmall
* Knife
* MeatCleaver
* Nightstick
* NotKnife
* Pan
* Racket
* Rifle
* Saucepan
* Screwdriver
* Shovel
* Sword
* Walkie
* Webbing
* Wrench


.. _scripts-item-bandagepower:

.. attribute:: BandagePower
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-basespeed:

.. attribute:: BaseSpeed
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-basevolumerange:

.. attribute:: BaseVolumeRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-bitedefense:

.. attribute:: BiteDefense
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-bloodlocation:

.. attribute:: BloodLocation
   :noindex:

:Type: array of string, separator: ``;``

:Allowed values:    ``Apron`` | ``Bag`` | ``Foot_L`` | ``Foot_R`` | ``ForeArm_L`` | ``ForeArm_R`` | ``FullHelmet`` | ``Groin`` | ``Hand_L`` | ``Hand_R`` | ``Hands`` | ``Head`` | ``Jacket`` | ``JumperNoSleeves`` | ``Jumper`` | ``LongJacket`` | ``LowerArms`` | ``LowerBody`` | ``LowerLeg_L`` | ``LowerLeg_R`` | ``LowerLegs`` | ``Neck`` | ``ShirtLongSleeves`` | ``ShirtNoSleeves`` | ``Shirt`` | ``Shoes`` | ``ShortsShort`` | ``Trousers`` | ``UpperArm_L`` | ``UpperArm_R`` | ``UpperArms`` | ``UpperBody`` | ``UpperLeg_L`` | ``UpperLeg_R`` | ``UpperLegs``

No description provided.


.. _scripts-item-bodylocation:

.. attribute:: BodyLocation
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Used to define which location on the human character this clothing item can be worn. Needs to be a valid `BodyLocation <https://pz-wiki-modding.github.io/PZ-API-Docs/java/item_body_locations.html>`_ value. You can also create new ones via `registries <https://pzwiki.net/wiki/Registries>`_.


.. _scripts-item-book_subject:

.. attribute:: book_subject
   :noindex:

:Type: array of string, separator: ``;``

Add a subject to the litterature item. The value needs to be an array of `BookSubject <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/scripting/objects/BookSubject.html>`_ values.

`book_subject <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-book-subject>`_ is for books while `magazine_subject <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-magazine-subject>`_ is for magazines.

This is notably used to pick a random book or magazine when spawning a book.


.. _scripts-item-boredomchange:

.. attribute:: BoredomChange
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

When negative, the item being consumed will reduce the `player's boredom <https://pzwiki.net/wiki/Bored>`_\ , with ``100`` the maximum amount of boredom of a player.

See also:

- :ref:`HungerChange <scripts-item-hungerchange>`
- :ref:`ThirstChange <scripts-item-thirstchange>`
- :ref:`UnhappyChange <scripts-item-unhappychange>`
- :ref:`StressChange <scripts-item-stresschange>`


.. _scripts-item-brakeforce:

.. attribute:: brakeForce
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-breaksound:

.. attribute:: BreakSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

The sound that will be played when the item breaks.


.. _scripts-item-bringtobearsound:

.. attribute:: BringToBearSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-bulletdefense:

.. attribute:: BulletDefense
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-bullethitarmoursound:

.. attribute:: BulletHitArmourSound
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canbandage:

.. attribute:: CanBandage
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canbarricade:

.. attribute:: CanBarricade
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canbeplaced:

.. attribute:: CanBePlaced
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canberemote:

.. attribute:: CanBeRemote
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canbereused:

.. attribute:: CanBeReused
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canbewrite:

.. attribute:: CanBeWrite
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canhaveholes:

.. attribute:: CanHaveHoles
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

Used to define whenever this item can get holes in it.


.. _scripts-item-canstack:

.. attribute:: CanStack
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canstorewater:

.. attribute:: CanStoreWater
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

Completely unused by the game.


.. _scripts-item-cantattackwithlowestendurance:

.. attribute:: CantAttackWithLowestEndurance
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-cantbefrozen:

.. attribute:: CantBeFrozen
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-canteat:

.. attribute:: CantEat
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-categories:

.. attribute:: Categories
   :noindex:

:Type: array of string, separator: ``;``

Categories are used for **melee** weapons and should not be used for ranged weapons. This is because the game notably sets a flag ``isMelee`` if there are any provided categories, which means adding categories to a ranged weapon will incorrectly mark it as melee. They are notably used to define the perk associated to the weapon, for XP gain purposes or weapon handling considerations.

Available values are the following, defined by the `WeaponCategory <https://albion.codeberg.page/PZ-JavaDocs/zombie/scripting/objects/WeaponCategory.html>`_ registry (which means you can define custom ones):


* ``base:axe``
* ``base:blunt``
* ``base:spear``
* ``base:improvised``
* ``base:longblade``
* ``base:smallblade``
* ``base:smallblunt``
* ``base:unarmed``

They also provide a damage modifier based on the category of the weapon (spear, axe, blunt):

.. code-block:: java

   damageMod = blunt  ? (3 < bluntLevel < 6 ? 1.1 : (bluntLevel > 7 ? 1.2 : 1.0)
             : (axe   ? (3 <  axeLevel  < 6 ? 1.1 : ( axeLevel  > 7 ? 1.2 : 1.0)
             : (spear ? (3 < spearLevel < 6 ? 1.1 : (spearLevel > 7 ? 1.2 : 1.0)
             : 1.0)))))

Items with the ``base:axe`` category will have lower chance of being damaged when hitting a tree. Items with the ``base:smallblade`` will reduce the time of staggering zombies from back attacks to the minimum.

See also:

- :ref:`DisplayCategory <scripts-item-displaycategory>`


.. _scripts-item-chancetofall:

.. attribute:: ChanceToFall
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-chancetospawndamaged:

.. attribute:: ChanceToSpawnDamaged
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-closekillmove:

.. attribute:: CloseKillMove
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Used to whenever this weapon can be used to do a close kill move, like knives to assassinate in the back.


.. _scripts-item-closesound:

.. attribute:: CloseSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-clothingextrasubmenu:

.. attribute:: ClothingExtraSubmenu
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`ClothingItem <scripts-item-clothingitem>`.


.. _scripts-item-clothingitem:

.. attribute:: ClothingItem
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

``ClothingItem`` references the clothing defined inside the `clothing.xml <https://pzwiki.net/wiki/Clothing.xml>`_ file. ``ClothingExtraSubmenu`` will define the name of the context menu option to equip the clothing item.

``ClothingItemExtra`` and ``ClothingItemExtraOption`` are used to define additional clothing equip options, they reference another item script block.


.. _scripts-item-clothingitemextra:

.. attribute:: ClothingItemExtra
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`ClothingItem <scripts-item-clothingitem>`.


.. _scripts-item-clothingitemextraoption:

.. attribute:: ClothingItemExtraOption
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`ClothingItem <scripts-item-clothingitem>`.


.. _scripts-item-colorblue:

.. attribute:: ColorBlue
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``255``

The blue component of the item's color, ranging from 0 to 255. This seems to be used for a lot of different purposes in the game, such as clothing tinting or world object model coloring.

See also:

- :ref:`ColorGreen <scripts-item-colorgreen>`
- :ref:`ColorRed <scripts-item-colorred>`


.. _scripts-item-colorgreen:

.. attribute:: ColorGreen
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``255``

The green component of the item's color, ranging from 0 to 255. This seems to be used for a lot of different purposes in the game, such as clothing tinting or world object model coloring.

See also:

- :ref:`ColorBlue <scripts-item-colorblue>`
- :ref:`ColorRed <scripts-item-colorred>`


.. _scripts-item-colorred:

.. attribute:: ColorRed
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``255``

The red component of the item's color, ranging from 0 to 255. This seems to be used for a lot of different purposes in the game, such as clothing tinting or world object model coloring.

See also:

- :ref:`ColorGreen <scripts-item-colorgreen>`
- :ref:`ColorBlue <scripts-item-colorblue>`


.. _scripts-item-combatspeedmodifier:

.. attribute:: CombatSpeedModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-conditionaffectscapacity:

.. attribute:: ConditionAffectsCapacity
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

Set whenever condition of the item can impact the capacity value of the container.


.. _scripts-item-conditionlowerchanceonein:

.. attribute:: ConditionLowerChanceOneIn
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``10``

`ConditionLowerChanceOneIn <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-conditionlowerchanceonein>`_ impacts the durability of the item, reducing the value
used to calculate the chance by doing ``chance = 1/ConditionLowerChanceOneIn``\ ,
which means increasing this parameter value will reduce the chance to damage the
item.

`ConditionMax <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-conditionmax>`_ sets the total durability pool, starting condition and repair ceiling. Make these two parameters high for robust military rifles, and low for a cheap civilian gun.


.. _scripts-item-conditionloweroffroad:

.. attribute:: ConditionLowerOffroad
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-conditionlowerstandard:

.. attribute:: ConditionLowerStandard
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-conditionmax:

.. attribute:: ConditionMax
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``10``

See parameter :ref:`ConditionLowerChanceOneIn <scripts-item-conditionlowerchanceonein>`.


.. _scripts-item-cookingsound:

.. attribute:: CookingSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

Custom sound to play when cooking this item.


.. _scripts-item-corpsesicknessdefense:

.. attribute:: CorpseSicknessDefense
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-cosmetic:

.. attribute:: Cosmetic
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-count:

.. attribute:: Count
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1``

The parameter is unused in the game scripts, unclear what it is used for.


.. _scripts-item-critdmgmultiplier:

.. attribute:: CritDmgMultiplier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``2.0``

Multiplier applied to the damage of a hit if it is a critical hit, applied inside `IsoGameCharacter.Hit() <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/characters/IsoGameCharacter.html#Hit(zombie.inventory.types.HandWeapon,zombie.characters.IsoGameCharacter,float,boolean,float,boolean)>`_. Two types of crits can trigger:


* A normal crit: ``damage *= max(2.0, CritDmgMultiplier)``
* Aim-at-floor stomp (melee only): ``damage *= max(5.0, CritDmgMultiplier)``

The default value of the ``HandWeapon`` class is ``2.0``. Values of ``3.0`` to ``5.0`` visibly spike crit damage while values above ``5.0`` also start boosting stomps.


.. _scripts-item-customcontextmenu:

.. attribute:: CustomContextMenu
   :noindex:

:Type: translation

Defines the context menu option name when eating or drinking an item. The value will be used to look up the corresponding translation key in the `ContextMenu <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#contextmenu>`_ translation file using the prefix ``ContextMenu_``. For example, if the value is ``Gobble``\ , the translation key ``ContextMenu_Gobble`` will be used.

By default, if the item is a ``base:food`` ItemType or has a `OpeningRecipe <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-openingrecipe>`_\ , the context menu option will be ``ContextMenu_Eat``. If the item has a `fluid container <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/component/component-fluidcontainer.html>`_ component, the option will be ``ContextMenu_Drink``.

The game uses the following values:


* ``Eat``
* ``Drink``
* ``Smoke``
* ``Sniff``
* ``Chew``
* ``Take``


.. _scripts-item-customeatsound:

.. attribute:: CustomEatSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Can be empty: True

Custom sound to play when eating or drinking this item. Set to an empty string to disable any sound from playing.


.. _scripts-item-digitalpadlock:

.. attribute:: DigitalPadlock
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Looks unused by the game.


.. _scripts-item-digtype:

.. attribute:: DigType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-disappearonuse:

.. attribute:: DisappearOnUse
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

No description provided.


.. _scripts-item-discomfortmodifier:

.. attribute:: DiscomfortModifier
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-displaycategory:

.. attribute:: DisplayCategory
   :noindex:

:Type: translation

.. role:: raw-html-m2r(raw)
   :format: html


Used to define the category being displayed in the inventory menu. The value needs to be a key which is used to refer to the translation in the `IG_UI <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#ig-ui>`_ translation file. The translation key will be :raw-html-m2r:`<code>IGUI_ItemCat_{value}</code>` where :raw-html-m2r:`<code>{value}</code>` is the value of this parameter. 

For example, if you want to display the category as "Weapons", the translation key will be ``IGUI_ItemCat_Weapons``.


.. _scripts-item-displayname:

.. attribute:: DisplayName
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

:Deprecated: replaced_by=None description='Naming an item should be done with a translation entry. See the [wiki](https://pzwiki.net/wiki/DisplayName) page for more information.' version='42.13.0'

Sets the name of the item which will be displayed in-game. It's recommended to use a translation entry for this parameter to allow localization of the item name.


.. _scripts-item-doordamage:

.. attribute:: DoorDamage
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1``

:Minimum: ``1``

Damage dealt to doors, windows, barricades and some vehicle/object hits. The damage to doors cannot go lower than 1, even in the formulas it is clamped to a minimum of 1. The formula used to retrieve the damage to doors is:

.. code-block::

   damage = max(1, DoorDamage * sharpness multiplier)

More parameters will impact the door damage based on where it is used.


.. _scripts-item-doorhitsound:

.. attribute:: DoorHitSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``BaseballBatHit``

Defines the sound that plays when hitting a door, window or any `thumpable <https://albion.codeberg.page/PZ-JavaDocs/zombie/iso/objects/IsoThumpable.html>`_ object.


.. _scripts-item-doubleclickrecipe:

.. attribute:: DoubleClickRecipe
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`craftRecipe <scripts-craftrecipe>`

Double clicking this item will trigger the specified crafting recipe, if possible to craft it.


.. _scripts-item-dropsound:

.. attribute:: DropSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-eattime:

.. attribute:: Eattime
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-eattype:

.. attribute:: EatType
   :noindex:

:Type: string

Used mostly on the Lua side and in `AnimNodes <https://pzwiki.net/wiki/AnimNode>`_ as a `condition <https://pz-wiki-modding.github.io/PZ-API-Docs/xml/animNode.html#m-conditions>`_ to mark what animation to use when eating this item. Based on the type of item, this is directly applied to the ``FoodType`` animation condition.

Here's a small summary of some special conditions:


* ``Pot`` and ``PotForged`` are applied directly, and will force the item to be held in the right hand and removing other items from the left hand, meant for a pot held with two hands.
* ``popcan`` forces drinking `timed action <https://pzwiki.net/wiki/Timed_Action_(Lua)>`_ ``maxTime`` to a flat ``160``.
* ``Candrink`` will make the player uses an item with the  spoon or `fork <https://pzwiki.net/wiki/Fork#Eating>`_ tag in their inventory. A "scraping" sound will also be played when using an utensil and 70% of the eating action is passed.
* ``Plate`` can also use a fork or spoon.
* ``2handbowl`` will use only spoons in the player inventory.

There also exists more generic ones:


* ``2hand``
* ``plate`` (different than ``Plate``\ )
* ``EatSmall``
* ``EatBox``

You can use any custom value which will be passed to the ``FoodType`` condition.


.. _scripts-item-ejectammosound:

.. attribute:: EjectAmmoSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-ejectammostartsound:

.. attribute:: EjectAmmoStartSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-ejectammostopsound:

.. attribute:: EjectAmmoStopSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-endurancechange:

.. attribute:: enduranceChange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

No description provided.


.. _scripts-item-engineloudness:

.. attribute:: engineLoudness
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-equippednosprint:

.. attribute:: EquippedNoSprint
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-equipsound:

.. attribute:: EquipSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-evolvedrecipe:

.. attribute:: EvolvedRecipe
   :noindex:

:Type: object (:abbr:`key-value types (Key-value association typings type1->type2. For example: 'string:float' is marked as 'string->float'.)`: block->string, :abbr:`kv separator (Key-value separator between type1 and type2. For example: 'type1:type2', the kv separator is ':'.)`: ':', :abbr:`pairs separator (Pairs separator between key-value pairs. For example: 'type1:type2;type1:type2', the pairs separator is ';'.)`: ';')

`EvolvedRecipe <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-evolvedrecipe>`_ is used to list the `evolved recipes <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/evolvedrecipe.html>`_ this item can be used in as an ingredient. The syntax needs to be as follows:

.. code-block:: zedscripts

   EvolvedRecipe = recipeName1:quantity1;recipeName2:quantity2;recipeName3:quantity3,

A custom flag ``cooked`` can also be added for specific recipes, for example:

.. code-block:: zedscripts

   EvolvedRecipe = recipeName1:quantity1|cooked;recipeName2:quantity2;recipeName3:quantity3,

Here the ``recipeName1`` will require the item to be cooked first before being used in the recipe.

A simpler syntax is also technically supported where the quantity can be omitted:

.. code-block:: zedscripts

   EvolvedRecipe = recipeName1;recipeName2:quantity2;recipeName3,

`EvolvedRecipeName <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-evolvedrecipename>`_ can be used to set the name of the item that will be displayed in the result item. That parameter gets ignored if the game language is not english, and due to a bug it won't even use the translation of the item so it will use the fullType.


.. _scripts-item-evolvedrecipename:

.. attribute:: EvolvedRecipeName
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`EvolvedRecipe <scripts-item-evolvedrecipe>`.


.. _scripts-item-explosionsound:

.. attribute:: ExplosionSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.

See also:

- :ref:`ExplosionRange <scripts-item_weapon-explosionrange>`
- :ref:`ExtraDamage <scripts-item_weapon-extradamage>`
- :ref:`FireRange <scripts-item_weapon-firerange>`
- :ref:`FireStartingEnergy <scripts-item_weapon-firestartingenergy>`
- :ref:`FireStartingChance <scripts-item_weapon-firestartingchance>`
- :ref:`SmokeRange <scripts-item_weapon-smokerange>`


.. _scripts-item-explosiontimer:

.. attribute:: ExplosionTimer
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-fabrictype:

.. attribute:: FabricType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-fatiguechange:

.. attribute:: fatigueChange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-fillfromdispensersound:

.. attribute:: FillFromDispenserSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``GetWaterFromDispenser``

The sound played when taking water from a dispenser. Some of the sounds that are commonly used in the base game are:


* ``GetWaterFromDispenser`` (default)
* ``GetWaterFromDispenserGlass``
* ``GetWaterFromDispenserCeramic``
* ``GetWaterFromDispenserPlasticMedium``
* ``GetWaterFromDispenserPlasticBig``
* ``GetWaterFromDispenserMetalMedium``
* ``GetWaterFromDispenserMetalBig``

See also:

- :ref:`FillFromLakeSound <scripts-item-fillfromlakesound>`
- :ref:`FillFromTapSound <scripts-item-fillfromtapsound>`
- :ref:`FillFromToiletSound <scripts-item-fillfromtoiletsound>`


.. _scripts-item-fillfromlakesound:

.. attribute:: FillFromLakeSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``GetWaterFromLake``

The sound played when taking water from a lake. Some of the sounds that are commonly used in the base game are:


* ``GetWaterFromLake`` (default)
* ``GetWaterFromLakeSmall``
* ``GetWaterFromLakeBottle``

See also:

- :ref:`FillFromDispenserSound <scripts-item-fillfromdispensersound>`
- :ref:`FillFromTapSound <scripts-item-fillfromtapsound>`
- :ref:`FillFromToiletSound <scripts-item-fillfromtoiletsound>`


.. _scripts-item-fillfromtapsound:

.. attribute:: FillFromTapSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``GetWaterFromTap``

The sound played when taking water from a tap. Some of the sounds that are commonly used in the base game are:


* ``GetWaterFromTap`` (default)
* ``GetWaterFromTapGlass``
* ``GetWaterFromTapCeramic``
* ``GetWaterFromTapPlasticMedium``
* ``GetWaterFromTapPlasticBig``
* ``GetWaterFromTapMetalMedium``
* ``GetWaterFromTapMetalBig``

See also:

- :ref:`FillFromDispenserSound <scripts-item-fillfromdispensersound>`
- :ref:`FillFromLakeSound <scripts-item-fillfromlakesound>`
- :ref:`FillFromToiletSound <scripts-item-fillfromtoiletsound>`


.. _scripts-item-fillfromtoiletsound:

.. attribute:: FillFromToiletSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Default: ``GetWaterFromToilet``

The sound played when taking water from a toilet. The only sound used by the base game is ``GetWaterFromToilet``.

See also:

- :ref:`FillFromDispenserSound <scripts-item-fillfromdispensersound>`
- :ref:`FillFromLakeSound <scripts-item-fillfromlakesound>`
- :ref:`FillFromTapSound <scripts-item-fillfromtapsound>`


.. _scripts-item-firefuelratio:

.. attribute:: FireFuelRatio
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

The ratio of fire fuel provided by the item. This value is multiplied by the item's `weight <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-weight>`_ which provides a burn time in hours.

.. code-block::

   burn time (hours) = weight * FireFuelRatio


.. _scripts-item-fishinglure:

.. attribute:: FishingLure
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-foodsicknesschange:

.. attribute:: FoodSicknessChange
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

Set the base food sickness change.

The amount of food sickness you get varies based on this parameter and other factors:


* burnt food will divide by 3 the amount of food sickness you get
* stale food will divide by 1.3
* rotten food will divide by 2.2
* cooked food will multiply by 1.3
* raw food provides this base value


.. _scripts-item-foodtype:

.. attribute:: FoodType
   :noindex:

:Type: string

Sets the food type of the item. A translation entry needs to be made for custom types which has the key ``ContextMenu_FoodType_<type>``.

To be a valid food item to feed to animals, the item needs to be of type ``Fruits`` or ``Vegetables``.


.. _scripts-item-goodhot:

.. attribute:: GoodHot
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

`GoodHot <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-goodhot>`_ reduces by a flat 2 the happiness change when eating this food hot. On the other hand, `BadCold <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-badcold>`_ increases by a flat 2 the unhappiness change when eating this food cold.


.. _scripts-item-guntype:

.. attribute:: GunType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-havechamber:

.. attribute:: HaveChamber
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

Whether the weapon has a chamber that can hold a round in addition to its magazine.


.. _scripts-item-headcondition:

.. attribute:: HeadCondition
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

The head condition of the item, which needs to be a value between 0 and 1000 (which is an extremely high limit). The following values are commonly used by the game are more around ~10:


* 3: spear with glass shard (the head is the glass shard, so breaks easily)
* 4: crude spear
* 5: long crude spear, jawbone bovide club
* 6: spear with hand fork
* 8: stone hammer
* 10: scythe, club hammer, forged hammer, hatchet, garden hoe
* 13: axes, pickaxes
* 15: stone axe, wood axe (higher because looks more durable ?)
* 20: stone mace
* 30: maces

This parameter is handled as an `attribute <https://albion.codeberg.page/PZ-JavaDocs/zombie/entity/components/attributes/Attribute.html#HeadCondition>`_ of the item.

The chance for the head condition to be lowered is impacted by `HeadConditionLowerChanceMultiplier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-headconditionlowerchancemultiplier>`_\ , the `maintenance <https://pzwiki.net/wiki/Maintenance>`_ level of the player as well as the level of the player in the skill used to achieve the action (combat, crafting, etc.). The general `condition lowering chance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-conditionlowerchanceonein>`_ of the item will also impact the head condition lowering chance. Lots of steps are involved for the final chance so it isn't detailed here.

If the head condition reaches zero, the item itself will break. The head condition will also impact the max `sharpness <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-sharpness>`_ of the item.

See also:

- :ref:`Sharpness <scripts-item-sharpness>`
- :ref:`HeadConditionMax <scripts-item-headconditionmax>`
- :ref:`HeadConditionLowerChanceMultiplier <scripts-item-headconditionlowerchancemultiplier>`
- :ref:`ConditionLowerChanceOneIn <scripts-item-conditionlowerchanceonein>`


.. _scripts-item-headconditionlowerchancemultiplier:

.. attribute:: HeadConditionLowerChanceMultiplier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

A multiplier used to determine the chance of the head condition being lowered when the item is used.

See also:

- :ref:`HeadCondition <scripts-item-headcondition>`
- :ref:`HeadConditionMax <scripts-item-headconditionmax>`


.. _scripts-item-headconditionmax:

.. attribute:: HeadConditionMax
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

The maximum value for the `head condition <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-headcondition>`_ of the item, between 0 and 1000. If the head condition goes over this value, it will be capped at this maximum.

If not provided but HeadCondition is set, the `max condition <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-conditionmax>`_ of the item is used instead.

See also:

- :ref:`HeadCondition <scripts-item-headcondition>`
- :ref:`HeadConditionLowerChanceMultiplier <scripts-item-headconditionlowerchancemultiplier>`
- :ref:`ConditionMax <scripts-item-conditionmax>`


.. _scripts-item-hearingmodifier:

.. attribute:: HearingModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-herbalisttype:

.. attribute:: HerbalistType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-hidden:

.. attribute:: Hidden
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-hitanglemod:

.. attribute:: HitAngleMod
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-hungerchange:

.. attribute:: HungerChange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

When negative, the item being consumed will reduce the `player's hunger <https://pzwiki.net/wiki/Hungry>`_\ , with ``100`` the maximum amount of hunger of a player.

See also:

- :ref:`UnhappyChange <scripts-item-unhappychange>`
- :ref:`ThirstChange <scripts-item-thirstchange>`
- :ref:`StressChange <scripts-item-stresschange>`
- :ref:`BoredomChange <scripts-item-boredomchange>`


.. _scripts-item-icon:

.. attribute:: Icon
   :noindex:

:Type: file

:Default: ``None``

Used to specify the icon of the item, usually used in the inventory and crafting menus to easily recognize the item. The icon file needs to be located inside the ``media/textures/`` folder and the file name must start with ``Item_``\ , and be of the extension ``.png``.

.. code-block::

   📁 media
     📁 textures
       📄 Item_iconName.png

When referencing the icon in the item script, you should not include the ``Item_`` prefix and the ``.png`` extension. For example, to reference the icon file above in the item script:

.. code-block::

   Icon = iconName,

Subfolders
""""""""""

Subfolders are not directly supported, but you can use some tricks to have them working. Here's a simple example:

.. code-block::

   Icon = subFolder/iconName,

Means your folder structure should be:

.. code-block::

   📁 media
     📁 textures
       📁 Item_subFolder
         📄 iconName.png

Notice how the ``Item_`` prefix is not on the file but on the folder in this case.

Food icons
""""""""""

Icons can be specified for rotten, cooked and burned food (\ ``ItemType = base:food,``\ ) by adding the following suffix to the icon files:


* ``Rotten`` or ``Spoiled`` for food that has rotten, meaning has passed the `DaysTotallyRotten <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-daystotallyrotten>`_ value.
* ``Cooked`` for food that has been cooked, meaning has passed the `MinutesToCook <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minutestocook>`_ value.
* ``Overdone`` or ``Burnt`` for food that has been cooked to the point of burning, meaning has passed the `MinutesToBurn <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minutestoburn>`_ value.

For example, take a food item with the icon file defined as such:

.. code-block::

   Icon = iconName,

To add variants based on food condition, you would have the following file structure:

.. code-block::

   📁 media
     📁 textures
       📄 Item_iconName.png
       📄 Item_iconNameCooked.png
       📄 Item_iconNameRotten.png
       📄 Item_iconNameBurnt.png

`IconsForTexture <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-iconsfortexture>`_ can be used alongside `WorldStaticModelsByIndex <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-worldstaticmodelsbyindex>`_ and `StaticModelsByIndex <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-staticmodelsbyindex>`_ to have variant icons for different models, and all for the same item definition. See those parameters definitions for more information.


.. _scripts-item-iconcolormask:

.. attribute:: IconColorMask
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-iconfluidmask:

.. attribute:: IconFluidMask
   :noindex:

:Type: file

Defines a mask that will receive the tint color of the `fluid contained <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/component/component-fluidcontainer.html#scripts-component-fluidcontainer>`_ within the item. This mask is applied over the original `icon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-icon>`_.

There is no official support for `IconsForTexture <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-iconsfortexture>`_ with fluid masks but the `Fluid Mask By Index API <https://pzwiki.net/wiki/Fluid_Mask_By_Index_API>`_ can be used to achieve similar functionality.

Similarly to the `icon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-icon>`_ parameter, the texture file of the mask must be stored inside the ``media/textures`` directory with the ``Item_`` prefix and ``png`` extension.

Taking on the example file structure in the `icon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-icon>`_ parameter description, your masks can be the following:

.. code-block::

   📁 media
     📁 textures
       📄 Item_iconName_Mask.png
       📄 Item_iconNameCooked_Mask.png
       📄 Item_iconNameRotten_MyFluidMask.png
       📄 Item_iconNameBurnt_DifferentNamingMask.png

*Note: the ``_Mask`` suffix is not mandatory (notice it not present in the two last icons) but is simply what the base game uses, so it's probably best to keep that convention.*


.. _scripts-item-iconsfortexture:

.. attribute:: IconsForTexture
   :noindex:

:Type: array of string, separator: ``;``

See parameter :ref:`Icon <scripts-item-icon>`.

See also:

- :ref:`StaticModelsByIndex <scripts-item-staticmodelsbyindex>`
- :ref:`WorldStaticModelsByIndex <scripts-item-worldstaticmodelsbyindex>`


.. _scripts-item-impactsound:

.. attribute:: ImpactSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

:Default: ``BaseballBatHit``

This parameter is unused by the game. You can pass ``null`` to define no sound.


.. _scripts-item-insertallbulletsreload:

.. attribute:: InsertAllBulletsReload
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-insertammosound:

.. attribute:: InsertAmmoSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-insertammostartsound:

.. attribute:: InsertAmmoStartSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-insertammostopsound:

.. attribute:: InsertAmmoStopSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-insulation:

.. attribute:: Insulation
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-inversecoughprobability:

.. attribute:: InverseCoughProbability
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-inversecoughprobabilitysmoker:

.. attribute:: InverseCoughProbabilitySmoker
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-iscookable:

.. attribute:: IsCookable
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

`IsCookable <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-iscookable>`_ marks as the item as cookable.

`MinutesToCook <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minutestocook>`_ controls how many in-game minutes it takes for the food to be fully cooked. 

`MinutesToBurn <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minutestoburn>`_ controls how many in-game minutes it takes for the food to burn. This value must be higher than `MinutesToCook <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minutestocook>`_ or your item will be instantly burnt before being fully cooked.

`RemoveNegativeEffectOnCooked <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-removenegativeeffectoncooked>`_ will remove any negative changes in thirst, unhappiness and boredom when the food is cooked.

`BadInMicrowave <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-badinmicrowave>`_ will set the unhappiness and boredom changes to ``5.0`` when cooked in a microwave.


.. _scripts-item-isdung:

.. attribute:: IsDung
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

No description provided.


.. _scripts-item-ishightier:

.. attribute:: IsHighTier
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-isportable:

.. attribute:: IsPortable
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-istelevision:

.. attribute:: IsTelevision
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-iswatersource:

.. attribute:: IsWaterSource
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-itemaftercleaning:

.. attribute:: ItemAfterCleaning
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-itemtype:

.. attribute:: ItemType
   :noindex:

:Type: string

:Required: True

:Allowed values:    ``base:alarmclock`` | ``base:alarmclockclothing`` | ``base:animal`` | ``base:clothing`` | ``base:container`` | ``base:drainable`` | ``base:food`` | ``base:key`` | ``base:literature`` | ``base:map`` | ``base:moveable`` | ``base:normal`` | ``base:radio`` | ``base:weapon`` | ``base:weaponpart``

Defines the class of the item which will impact which parameters the item can take and its properties as well as how it is used by the player. Clothing for instance will handle differently their texture and model in comparison to the other type of items, containers can hold items and weapons can be used by the player to attack and deal damage. You cannot use a custom class of item and only the ones accepted by the game.


.. _scripts-item-itemwhendry:

.. attribute:: ItemWhenDry
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

See parameter :ref:`Wet <scripts-item-wet>`.


.. _scripts-item-keepondeplete:

.. attribute:: KeepOnDeplete
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-knockbackonnodeath:

.. attribute:: KnockBackOnNoDeath
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

No description provided.


.. _scripts-item-knockdownmod:

.. attribute:: KnockdownMod
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Deprecated: replaced_by=None description='This parameter is not used by the base game.' version=None

:Default: ``1.0``

No description provided.


.. _scripts-item-lightdistance:

.. attribute:: LightDistance
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`LightStrength <scripts-item-lightstrength>`.


.. _scripts-item-lightstrength:

.. attribute:: LightStrength
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

`LightDistance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-lightdistance>`_ is used to determine the radius of the light emitted by the item. It is compared to the `Manhattan distance <https://en.wikipedia.org/wiki/Taxicab_geometry>`_ of the item to the square. The higher the value, the higher is the radius of the light.

`LightStrength <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-lightstrength>`_ will boost the light emitted.

.. code-block::

   new_light_level = current_light_level + 3 * LightStrength * (1 - clamp(dist / LightDistance, 0.0, 1.0))

The ``new_light_level`` is limited to a maximum of ``2.5``.


.. _scripts-item-lowlightbonus:

.. attribute:: LowLightBonus
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Is useless: :abbr:`True (Means that the property is properly parsed but will do nothing.)`

No description provided.


.. _scripts-item-magazine_subject:

.. attribute:: magazine_subject
   :noindex:

:Type: array of string, separator: ``;``

You can find a list of subjects in the `MagazineSubject <https://pz-wiki-modding.github.io/PZ-API-Docs/java/magazine_subject.html>`_.


.. _scripts-item-makeuptype:

.. attribute:: MakeUpType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-manuallyremovespentrounds:

.. attribute:: ManuallyRemoveSpentRounds
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-map:

.. attribute:: Map
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-maxammo:

.. attribute:: MaxAmmo
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`MagazineType <scripts-item_weapon-magazinetype>`.

See also:

- :ref:`MagazineType <scripts-item-magazinetype>`
- :ref:`AmmoType <scripts-item-ammotype>`
- :ref:`AmmoBox <scripts-item-ammobox>`


.. _scripts-item-maxcapacity:

.. attribute:: MaxCapacity
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``-1``

No description provided.


.. _scripts-item-maxchannel:

.. attribute:: MaxChannel
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``108000``

No description provided.


.. _scripts-item-maxdamage:

.. attribute:: MaxDamage
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.5``

Rolls the hit damage of the weapon between ``MinDamage`` and ``MaxDamage``.

`WeaponParts <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_ can modify the damage of the weapon with the `DamageModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-damagemodifier>`_ parameter. When equipped, a `WeaponPart <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_ will increase the minimum and maximum damage of the weapon by the provided value. You are not limited to positive values, you can also add damage debuffs to the weapon by providing negative values.


.. _scripts-item-maxitemsize:

.. attribute:: MaxItemSize
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-maxrange:

.. attribute:: MaxRange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

`MaxRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxrange>`_ is a stat which is directly applied to a `HandWeapon <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/HandWeapon.html>`_ while `MaxRangeModifier <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxrangemodifier>`_ is applied to `weapon parts <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/WeaponPart.html>`_.

The `MaxRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-maxrange>`_ of a weapon is used to determine the maximum distance the weapon can shoot. Targets beyond ``effectiveMaxRange`` calculated with the formula below simply can't be reached, the parameter is a hard cutoff, not a penalty in damage or anything like that.

.. code-block::

   effectiveMaxRange = MaxRange + AimingPerkRangeModifier x (AimingLevel / 2.0)

All rifles from the base game have a ``AimingPerkRangeModifier`` of 0, so `aiming level <https://pzwiki.net/wiki/Aiming>`_ has no effect on the range of guns. Set it above 0 to give skilled players extra reach.


.. _scripts-item-mechanicsitem:

.. attribute:: MechanicsItem
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-mediacategory:

.. attribute:: MediaCategory
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-medical:

.. attribute:: Medical
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-metalvalue:

.. attribute:: MetalValue
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

Used to define whenever the item contains metals, but is also redundant to the tag ``base:hasmetal``. While the tag indicates the presence of metal, this value can specify the amount or proportion of metal content. The following values are typical but not exhaustive (intermediate values are commonly used):


* ``1.0`` - lighters, lipsticks, batteries (cars and small), nails
* ``3.0`` - watches
* ``5.0`` - keys, key rings, corkscrews
* ``10.0`` - flashlights, soda cans
* ``15.0`` - padlocks, food cans, small tools
* ``20.0`` - metal sheets, buckets
* ``25.0`` - tool parts, small tools
* ``30.0`` - civilian ammo boxes
* ``40.0`` - military ammo boxes
* ``70.0`` - large tools partially containing metal
* ``150.0`` - large tools fully metal based
* ``300.0`` to ``400.0`` - ammo cartons
* ``500.0`` - generators


.. _scripts-item-micrange:

.. attribute:: MicRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-minchannel:

.. attribute:: MinChannel
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``88000``

No description provided.


.. _scripts-item-mindamage:

.. attribute:: MinDamage
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

See parameter :ref:`MaxDamage <scripts-item-maxdamage>`.


.. _scripts-item-minimumswingtime:

.. attribute:: MinimumSwingtime
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-minrange:

.. attribute:: MinRange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

Hard minimum attack distance. If the target is closer than ``MinRange``\ , the ballistics controller does not register the shot and the game may force a melee swap. This is a binary threshold, not a penalty band. Separate from `MinSightRange <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-minsightrange>`_.

Long rifles should be hard to use in tight spaces. ``0.2`` to ``0.35`` is a small gap but ``0.61`` is noticeably limiting indoors.


.. _scripts-item-minutestoburn:

.. attribute:: MinutesToBurn
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``120.0``

See parameter :ref:`IsCookable <scripts-item-iscookable>`.


.. _scripts-item-minutestocook:

.. attribute:: MinutesToCook
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``60.0``

See parameter :ref:`IsCookable <scripts-item-iscookable>`.


.. _scripts-item-modelweaponpart:

.. attribute:: ModelWeaponPart
   :noindex:

:Type: array of string, separator: `` ``

:Allowed duplicates: True

No description provided.


.. _scripts-item-multiplehitconditionaffected:

.. attribute:: MultipleHitConditionAffected
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Deprecated: replaced_by=None description='This parameter is not used by the base game.' version=None

No description provided.


.. _scripts-item-muzzleflashmodelkey:

.. attribute:: MuzzleFlashModelKey
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`model <scripts-model>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-neckprotectionmodifier:

.. attribute:: NeckProtectionModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-needtobeclosedoncereload:

.. attribute:: needtobeclosedoncereload
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-noiseduration:

.. attribute:: NoiseDuration
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-noiserange:

.. attribute:: NoiseRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-notransmit:

.. attribute:: NoTransmit
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-npcsoundboost:

.. attribute:: NPCSoundBoost
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-numberofpages:

.. attribute:: NumberOfPages
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``-1``

See parameter :ref:`SkillTrained <scripts-item-skilltrained>`.


.. _scripts-item-numlevelstrained:

.. attribute:: NumLevelsTrained
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``1``

See parameter :ref:`SkillTrained <scripts-item-skilltrained>`.


.. _scripts-item-onbreak:

.. attribute:: OnBreak
   :noindex:

:Type: callback

Triggered when the item condition drops below 0.


.. _scripts-item-oncreate:

.. attribute:: OnCreate
   :noindex:

:Type: callback

Triggered when the item is instantiated.


.. _scripts-item-oneat:

.. attribute:: OnEat
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-onlyacceptcategory:

.. attribute:: OnlyAcceptCategory
   :noindex:

:Type: string

Makes sure only items with the specified `ItemCategory <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/itemcategory.html>`_ corresponding to the provided value of this parameter can be inserted into the container.


.. _scripts-item-openingrecipe:

.. attribute:: OpeningRecipe
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-opensound:

.. attribute:: OpenSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-originx:

.. attribute:: OriginX
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

Seems to indicate the coordinates this item is associate to, mostly used for keys.


.. _scripts-item-originy:

.. attribute:: OriginY
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`OriginX <scripts-item-originx>`.


.. _scripts-item-originz:

.. attribute:: originZ
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`OriginX <scripts-item-originx>`.


.. _scripts-item-otherhandrequire:

.. attribute:: OtherHandRequire
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-otherhanduse:

.. attribute:: OtherHandUse
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-padlock:

.. attribute:: Padlock
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-pagetowrite:

.. attribute:: PageToWrite
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-placedsprite:

.. attribute:: PlacedSprite
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-placemultiplesound:

.. attribute:: PlaceMultipleSound
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-placeonesound:

.. attribute:: PlaceOneSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-poisondetectionlevel:

.. attribute:: PoisonDetectionLevel
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

See parameter :ref:`PoisonPower <scripts-item-poisonpower>`.


.. _scripts-item-poisonpower:

.. attribute:: PoisonPower
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

`PoisonPower <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-poisonpower>`_ defines the strength of the poison, where a positive value will make the food poisonous.

`PoisonDetectionLevel <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-poisondetectionlevel>`_ doesn't seem to be useful, where a positive value will make it pass all the checks anyway, so increasing that value doesn't do anything.]

You can also mark an item to be shown as poisonous to the player by adding the `ItemTag <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtag>`_ ``base:showpoison``.

The parameters `Poison <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-poison>`_ and `UseForPoison <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-useforpoison>`_ look unused.


.. _scripts-item-pourtype:

.. attribute:: PourType
   :noindex:

:Type: string

Sets an identifier for the pouring type. This will set the ``PourType`` `condition <https://pzwiki.net/wiki/Conditions>`_ of `AnimNode <https://pzwiki.net/wiki/AnimNode>`_ to the provided value when doing different actions:


* pouring, dumping, adding liquid etc
* fertilizing
* curing a plant

Specific values have different effects:


* ``Bucket`` will cause the item to play the sound ``Base.PourLiquidOnGroundMetal`` with the `tag <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-tags>`_ ``base:hasmetal`` when pouring liquid.
* ``Pot`` will also play ``Base.PourLiquidOnGroundMetal`` but without the need for the tag.
* Other values will play ``Base.PourLiquidOnGround`` when pouring liquid.


.. _scripts-item-primaryanimmask:

.. attribute:: primaryAnimMask
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-projectileweightcenter:

.. attribute:: ProjectileWeightCenter
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-protectfromrainwhenequipped:

.. attribute:: ProtectFromRainWhenEquipped
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-putinsound:

.. attribute:: PutInSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-rackaftershoot:

.. attribute:: RackAfterShoot
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-racksound:

.. attribute:: RackSound
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-rainfactor:

.. attribute:: RainFactor
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-readtype:

.. attribute:: ReadType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-reduceinfectionpower:

.. attribute:: ReduceInfectionPower
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-reloadtime:

.. attribute:: Reloadtime
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-remotecontroller:

.. attribute:: RemoteController
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-remoterange:

.. attribute:: RemoteRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-removeonbroken:

.. attribute:: RemoveOnBroken
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

No description provided.


.. _scripts-item-removeunhappinesswhencooked:

.. attribute:: RemoveUnhappinessWhenCooked
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-replaceinprimaryhand:

.. attribute:: ReplaceInPrimaryHand
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-replaceinsecondhand:

.. attribute:: ReplaceInSecondHand
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-replaceondeplete:

.. attribute:: ReplaceOnDeplete
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

When providing a `ReplaceOnDeplete <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-replaceondeplete>`_\ , the moment the item is depleted (e.g. a drainable item has no uses left anymore), it will be replaced by the item defined in this parameter. If this is empty, the item will be deleted without any replacement. This can notably be used to replace towels with a `wet <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-wet>`_ towel.

`ReplaceOnExtinguish <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-replaceonextinguish>`_ on the other hand is used for `light sources items <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-lightstrength>`_ to swap between the lit and unlit version of the item when it is fully drained.

`ReplaceOnRotten <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-replaceonrotten>`_ is used for food items to swap to a different rotten version of items when they are fully rotten. This is actually not used to make an item rotten, which is natively handled by the game when providing `DaysFresh <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-daysfresh>`_ and `DaysTotallyRotten <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-daystotallyrotten>`_ but instead when the item isn't necessary bad to eat after the days rotten duration, like ice cream becoming melted for example.

`ReplaceOnUse <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-replaceonuse>`_ is used whenever an item is used, to replace it with another item. Used for containers containing food items to provide the container back after the food is eaten, or for dirty items getting cleaned.


.. _scripts-item-replaceonextinguish:

.. attribute:: ReplaceOnExtinguish
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-replaceonuse:

.. attribute:: ReplaceOnUse
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`item <scripts-item>`, with :ref:`scripts-module`

No description provided.


.. _scripts-item-replaceonuseon:

.. attribute:: ReplaceOnUseOn
   :noindex:

:Type: array of string, separator: ``-``

Unclear what this does exactly.


.. _scripts-item-requireinhandorinventory:

.. attribute:: RequireInHandOrInventory
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-requiresequippedbothhands:

.. attribute:: RequiresEquippedBothHands
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

When set to true, the item will have a new tooltip showing the item needs to be equipped in both hands. This however doesn't seem to impact whenever the player should equip it in both hands as two handed weapons use `TwoHandedWeapon <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-twohandweapon>`_ for that, and moveable objects can only be caried in both hands, and there are no usage of this parameter anywhere else but the tooltip code.


.. _scripts-item-researchablerecipes:

.. attribute:: Researchablerecipes
   :noindex:

:Type: array of block, separator: ``;``

Specifies a list of crafting recipes that this item can be used to research.


.. _scripts-item-runspeedmodifier:

.. attribute:: RunSpeedModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-scaleworldicon:

.. attribute:: ScaleWorldIcon
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-scratchdefense:

.. attribute:: ScratchDefense
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-secondaryanimmask:

.. attribute:: secondaryAnimMask
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-sensorrange:

.. attribute:: SensorRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-sharpness:

.. attribute:: Sharpness
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

The sharpness of the item which needs to be a value between 0.0 and 1.0. By default however, it should be set to 1.0 which represents maximum sharpness. If you set it to a lower value, it means the item will never spawn with 100% sharpness.

This parameter is handled as an `attribute <https://albion.codeberg.page/PZ-JavaDocs/zombie/entity/components/attributes/Attribute.html#Sharpness>`_ of the item.

The sharpness value is used for a sharpness multipler that is applied to the weapon maximum damage, door damage and tree damage. Its value decreases when using the item.

It is calculated the following way:

.. code-block:: java

   sharpness = sharpness attribute ? (sharpness + 1.0) / 2.0 : 1.0

This means that if the item has no sharpness attribute, it will be considered to have a sharpness multipler of 1.0, but if the sharpness attribute is present, then the multiplier varies from 0.5 (sharpness=0.0) to 1.0 (sharpness=1.0).

The weapon's maximum damage varies between the minimum and maximum damage values based on the current sharpness multiplier:

.. code-block:: java

   maxDamage = sharpness attribute 
               ? (maxDamage - minDamage) * sharpnessMultiplier + minDamage 
               : maxDamage

Door and tree damage vary the same way with the sharpness multiplier:

.. code-block:: java

   finalDamage = damage * sharpnessMultiplier

The critical damage multiplier is also impacted by the sharpness multiplier:

.. code-block:: java

   finalCriticalDamage = sharpness attribute 
                         ? criticalDamage * sharpnessMultiplier 
                         : criticalDamage

This critical damage multiplier is applied to the damage value that the player receives, with a maximum value of 5.0.

The maximum sharpness value of the item is also impacted by the `head condition <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-headcondition>`_ of the item, if present:

.. code-block:: java

   maxSharpness = head condition attribute
                  ? headCondition / maxHeadCondition
                  : condition / maxCondition

Sharppening the item has a chance to lower the item's `condition <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-conditionlowerchanceonein>`_.

See also:

- :ref:`HeadCondition <scripts-item-headcondition>`


.. _scripts-item-shoutmultiplier:

.. attribute:: ShoutMultiplier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-shouttype:

.. attribute:: ShoutType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-skilltrained:

.. attribute:: SkillTrained
   :noindex:

:Type: string

:Default: (empty)

`SkillTrained <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-skilltrained>`_ is used to determine which skill the player will start training when reading this literature.

`LvlSkillTrained <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-lvlskilltrained>`_ indicates at what level this literature can be used to start training the skill. `NumLevelsTrained <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-numlevelstrained>`_ marks how many level can be trained thanks to this literature.


.. _scripts-item-smokerange:

.. attribute:: SmokeRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-soundgain:

.. attribute:: SoundGain
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-soundmap:

.. attribute:: SoundMap
   :noindex:

:Type: object (:abbr:`key-value types (Key-value association typings type1->type2. For example: 'string:float' is marked as 'string->float'.)`: string->block, :abbr:`kv separator (Key-value separator between type1 and type2. For example: 'type1:type2', the kv separator is ':'.)`: ' ', :abbr:`pairs separator (Pairs separator between key-value pairs. For example: 'type1:type2;type1:type2', the pairs separator is ';'.)`: ';')

:Allowed duplicates: True

No description provided.


.. _scripts-item-soundparameter:

.. attribute:: SoundParameter
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-soundradius:

.. attribute:: SoundRadius
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

Defines the sound radius that is produced by the item when it makes a sound. This generally applies to weapons or alarm items.


.. _scripts-item-soundvolume:

.. attribute:: SoundVolume
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-spawnwith:

.. attribute:: SpawnWith
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-splatbloodonnodeath:

.. attribute:: SplatBloodOnNoDeath
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-splatnumber:

.. attribute:: SplatNumber
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``2``

No description provided.


.. _scripts-item-splatsize:

.. attribute:: SplatSize
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-staticmodel:

.. attribute:: StaticModel
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`model <scripts-model>`, with :ref:`scripts-module`

`StaticModel <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-staticmodel>`_ is used to define the model of the item being held in hands. On the other hand, `WorldStaticModel <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-worldstaticmodel>`_ is used to define the model of the item being placed in the world. The two models can be different, for example a bucket can have a handle that is up when held in hands, but down when placed in the world.

See also:

- :ref:`WeaponSprite <scripts-item-weaponsprite>`
- :ref:`WorldStaticModel <scripts-item-worldstaticmodel>`
- :ref:`StaticModelsByIndex <scripts-item-staticmodelsbyindex>`
- :ref:`WorldStaticModelsByIndex <scripts-item-worldstaticmodelsbyindex>`


.. _scripts-item-staticmodelsbyindex:

.. attribute:: StaticModelsByIndex
   :noindex:

:Type: array of string, separator: ``;``

`StaticModelsByIndex <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-staticmodelsbyindex>`_ and `WorldStaticModelsByIndex <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-worldstaticmodelsbyindex>`_ can be used to define multiple models for the same item definition, which is useful for variants of the same item (e.g. a weapon with different skins). You can use `IconsForTexture <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-iconsfortexture>`_ alongside those to define different `icons <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-icon>`_ for each variant. Here's an example usage with three variants of the same item:

.. code-block:: zedscripts

   StaticModelsByIndex = AK47;AK47_Desert;AK47_Woodland,
   WorldStaticModelsByIndex = AK47;AK47_Desert;AK47_Woodland,
   IconsForTexture = AK47;AK47_Desert;AK47_Woodland,

See also:

- :ref:`StaticModel <scripts-item-staticmodel>`
- :ref:`WorldStaticModel <scripts-item-worldstaticmodel>`
- :ref:`IconsForTexture <scripts-item-iconsfortexture>`


.. _scripts-item-stomppower:

.. attribute:: StompPower
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-stresschange:

.. attribute:: StressChange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

When positive, the item being consumed will decrease the `player's stress <https://pzwiki.net/wiki/Stressed>`_\ , with ``100`` the maximum amount of stress of a player.

See also:

- :ref:`HungerChange <scripts-item-hungerchange>`
- :ref:`ThirstChange <scripts-item-thirstchange>`
- :ref:`UnhappyChange <scripts-item-unhappychange>`
- :ref:`BoredomChange <scripts-item-boredomchange>`


.. _scripts-item-subcategory:

.. attribute:: SubCategory
   :noindex:

:Type: string

:Default: (empty)

No description provided.


.. _scripts-item-survivalgear:

.. attribute:: SurvivalGear
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

If set to true, this will mark this item's loot type as ``SurvivalGears``\ , which affects how likely the item is to appear based on the sandbox option ``SurvivalGearsLootNew``. By default, the loot modifier for ``SurvivalGears`` items is set to ``0.6``.


.. _scripts-item-suspensioncompression:

.. attribute:: suspensionCompression
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-suspensiondamping:

.. attribute:: suspensionDamping
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-swingamountbeforeimpact:

.. attribute:: SwingAmountBeforeImpact
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-swinganim:

.. attribute:: SwingAnim
   :noindex:

:Type: string

:Default: ``Rifle``

No description provided.


.. _scripts-item-swingtime:

.. attribute:: Swingtime
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-tags:

.. attribute:: Tags
   :noindex:

:Type: array of string, separator: ``;``

A list of tags to assign to the item. Tags are used by the game to easily identify properties of the items from the Lua or Java. This can notably be used in `craftRecipes <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html>`_.

For example:

.. code-block:: zedscripts

   Tags = base:egg;base:hasmetal,

You can find a list of all tags on the `PZ API Doc <https://pz-wiki-modding.github.io/PZ-API-Docs/java/item_tags.html>`_. The pzwiki also provides a list of every items (per full type) associated to tags `here <https://pzwiki.net/wiki/Item_tag>`_.

To create a custom tag, you have to first create its definition in your mod's `registries <https://pzwiki.net/wiki/Registries>`_. In the ``registries.lua`` file, define the following by renaming the various elements to fit your mod name, id etc:

.. code-block:: lua

   YourModRegistry = {}
   YourModRegistry.YOUR_TAG_NAME = ItemTag.register("yourmodid:yourtagname")

You can then use that tag ``yourmodid:yourtagname`` in your item definition. And you can use the stored ItemTag reference ``YourModRegistry.YOUR_TAG_NAME`` in your Lua code.


.. _scripts-item-thirstchange:

.. attribute:: ThirstChange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

When positive, the item being consumed will decrease the `player's thirst <https://pzwiki.net/wiki/Thirsty>`_\ , with ``100`` the maximum amount of thirst of a player.

See also:

- :ref:`HungerChange <scripts-item-hungerchange>`
- :ref:`UnhappyChange <scripts-item-unhappychange>`
- :ref:`StressChange <scripts-item-stresschange>`
- :ref:`BoredomChange <scripts-item-boredomchange>`


.. _scripts-item-ticksperequipuse:

.. attribute:: ticksPerEquipUse
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

:Default: ``30``

No description provided.


.. _scripts-item-tohitmodifier:

.. attribute:: ToHitModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Deprecated: replaced_by=None description='This parameter is not used by the base game.' version=None

:Default: ``1.0``

No description provided.


.. _scripts-item-tooltip:

.. attribute:: Tooltip
   :noindex:

:Type: translation

Defines the tooltip of the item. The value needs to be a translation key preferably in the `Tooltip.json <https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html#tooltip>`_ translation file. If the translation key doesn't exist, the value will be used as the tooltip instead.


.. _scripts-item-torchcone:

.. attribute:: TorchCone
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-torchdot:

.. attribute:: TorchDot
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``0.96``

No description provided.


.. _scripts-item-transmitrange:

.. attribute:: TransmitRange
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-trap:

.. attribute:: Trap
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``False``

No description provided.


.. _scripts-item-treedamage:

.. attribute:: TreeDamage
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-triggerexplosiontimer:

.. attribute:: triggerExplosionTimer
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-twoway:

.. attribute:: TwoWay
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-type:

.. attribute:: Type
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

:Deprecated: replaced_by='ItemType' description=None version='42.13.0'

Used to set the class of the item, which will influence parameters available.


.. _scripts-item-unequipsound:

.. attribute:: UnequipSound
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`sound <scripts-sound>`, with :ref:`scripts-module`

Defines the sound that plays when the item gets unequipped.


.. _scripts-item-unhappychange:

.. attribute:: UnhappyChange
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

When positive, the item being consumed will decrease the `player's unhappiness <https://pzwiki.net/wiki/Unhappy>`_\ , with ``100`` the maximum amount of unhappiness of a player.

See also:

- :ref:`HungerChange <scripts-item-hungerchange>`
- :ref:`ThirstChange <scripts-item-thirstchange>`
- :ref:`StressChange <scripts-item-stresschange>`
- :ref:`BoredomChange <scripts-item-boredomchange>`


.. _scripts-item-usedelta:

.. attribute:: UseDelta
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``0.03125``

Used to set the number of `uses <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/InventoryItem.html#getCurrentUses()>`_ for the item where its durability has a value of ``1`` when full and ``0`` when empty. For example, a `base:drainable <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_ item with a ``UseDelta`` of ``0.03125`` (the default value) will have 32 uses ($1/0.03125$) before it is depleted.

Additionally, a modder can determine how long a battery will last (as In-Game Hours) for a battery-powered device by using the following formula: ``# of Hours = 1 / (useDelta * 6)``

When used for `Clothing items <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemtype>`_\ , the ``UseDelta`` is used to indicate the amount of durability lost for `oxygen tanks <https://pzwiki.net/wiki/Oxygen_Tank>`_ for items with the `ItemTag <https://pz-wiki-modding.github.io/PZ-API-Docs/java/item_tags.html>`_ ``base:scba`` or `gas mask filters <https://pzwiki.net/wiki/Gas_Mask_Filter>`_ for items with the ItemTags ``base:gasmask``\ , ``base:respirator`` or ``base:improvisedgasmask``.

Some vanilla food items are using that parameter but it doesn't seem to be used for those anywhere. There's uses for it in the Java for Drainable, Weapon and Radio items, but it doesn't seem to be limited to those.


.. _scripts-item-usesbattery:

.. attribute:: UsesBattery
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-useself:

.. attribute:: UseSelf
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-usewhileequipped:

.. attribute:: UseWhileEquipped
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``True``

No description provided.


.. _scripts-item-usewhileunequipped:

.. attribute:: UseWhileUnequipped
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-useworlditem:

.. attribute:: UseWorldItem
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-vehiclepartmodel:

.. attribute:: VehiclePartModel
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-vehicletype:

.. attribute:: VehicleType
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-visionmodifier:

.. attribute:: VisionModifier
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

Modifier to the ability for the player `to see clearly <https://albion.codeberg.page/PZ-JavaDocs/zombie/characters/IsoGameCharacter.html#getWornItemsVisionModifier()>`_. A value of ``1.0`` means no changes, while lower values reduce the player's vision. Multiple clothing items with vision modifiers will have their effects combined.

This stat also seems to be affecting zombies' vision and might in theory be able to make zombies pratically blind thanks to a very low vision modifier (a value of ``0.0`` is not possible as it will cause zero division errors).


.. _scripts-item-visualaid:

.. attribute:: VisualAid
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

:Default: ``False``

Sets an item as a visual aid, such as glasses where `short sighted <https://pzwiki.net/wiki/Short_Sighted>`_ characters will see blurry without them.

While this parameter can be set for any items, pratically only worn items (clothing) will have an effect.


.. _scripts-item-waterresistance:

.. attribute:: WaterResistance
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

`WaterResistance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-waterresistance>`_ is used to define how much the clothing item will resist water. The higher the value, the more resistant the clothing item will be to water. A value of ``1.0`` means the clothing item is fully waterproof, while a value of ``0.0`` means it is not waterproof at all.

This is the exact same process for `WindResistance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-windresistance>`_ but for wind instead of water.


.. _scripts-item-weaponhitarmoursound:

.. attribute:: WeaponHitArmourSound
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-weaponlength:

.. attribute:: WeaponLength
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``0.4``

No description provided.


.. _scripts-item-weaponsprite:

.. attribute:: WeaponSprite
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`model <scripts-model>`, with :ref:`scripts-module`

Defines the model of the weapon. If `StaticModel <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-staticmodel>`_ is not provided, the static model will be WeaponSprite. You can also define variants of a weapon model by using `StaticModelsByIndex <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-staticmodelsbyindex>`_.

See also:

- :ref:`StaticModel <scripts-item-staticmodel>`
- :ref:`WorldStaticModel <scripts-item-worldstaticmodel>`
- :ref:`StaticModelsByIndex <scripts-item-staticmodelsbyindex>`


.. _scripts-item-weaponspritesbyindex:

.. attribute:: WeaponSpritesByIndex
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-weaponweight:

.. attribute:: WeaponWeight
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

No description provided.


.. _scripts-item-weight:

.. attribute:: Weight
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``1.0``

:Minimum: ``0.0``

`Weight <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-weight>`_ sets the weight of the item, or more commonly refered to as a `encumbrance <https://pzwiki.net/wiki/Heavy_load>`_. `Weapon parts <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/types/WeaponPart.html>`_ will impact the weight of the weapon when attached. Will also impact stamina drain when `UseEndurance <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-useendurance>`_ is ``true``. You need to make sure to add a `translation <https://pzwiki.net/wiki/Item_(scripts)#Display_name>`_ to the item or the weight will not work in-game.

`WeightEmpty <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-weightempty>`_ is used to set the weight of a drainable when it is empty.

`WeightWet <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-weightwet>`_ is used to set the weight of a clothing item when it is wet. The weight of the clothing item will be interpolated between ``Weight`` and ``WeightWet`` based on the `wetness <https://demiurgequantified.github.io/ProjectZomboidJavaDocs/zombie/inventory/InventoryItem.html#getWetness()>`_ of the clothing item.


.. _scripts-item-weightempty:

.. attribute:: WeightEmpty
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`Weight <scripts-item-weight>`.


.. _scripts-item-weightwet:

.. attribute:: WeightWet
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`Weight <scripts-item-weight>`.


.. _scripts-item-wet:

.. attribute:: Wet
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

`Wet <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-wet>`_ marks the item as being wet. This is notably used for towels alongside the `WetCooldown <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-wetcooldown>`_ which indicates how long the item will stay wet before drying out.

When the item is dry, it is another item marked with the parameter `ItemWhenDry <https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html#scripts-item-itemwhendry>`_.


.. _scripts-item-wetcooldown:

.. attribute:: WetCooldown
   :noindex:

:Type: :abbr:`float (Specifies a decimal number.)`

:Default: ``-1.0``

See parameter :ref:`Wet <scripts-item-wet>`.


.. _scripts-item-wheelfriction:

.. attribute:: wheelFriction
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-windresistance:

.. attribute:: WindResistance
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

See parameter :ref:`WaterResistance <scripts-item-waterresistance>`.


.. _scripts-item-withdrainable:

.. attribute:: WithDrainable
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-withoutdrainable:

.. attribute:: WithoutDrainable
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-worldobjectsprite:

.. attribute:: WorldObjectSprite
   :noindex:

:Type: string

References a sprite identifier (i.e. ``appliances_misc_01_4``\ ).


.. _scripts-item-worldrender:

.. attribute:: WorldRender
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-item-worldstaticmodel:

.. attribute:: WorldStaticModel
   :noindex:

:Type: :abbr:`block (Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id)`: :ref:`model <scripts-model>`, with :ref:`scripts-module`

See parameter :ref:`StaticModel <scripts-item-staticmodel>`.


.. _scripts-item-worldstaticmodelsbyindex:

.. attribute:: WorldStaticModelsByIndex
   :noindex:

:Type: array of string, separator: ``;``

See parameter :ref:`StaticModelsByIndex <scripts-item-staticmodelsbyindex>`.


