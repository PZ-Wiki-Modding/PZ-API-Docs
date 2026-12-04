.. _scripts-sound:

sound
=====

:Soft Override: Unknown

Makes one or more sound clips available for use in the game. Multiple clips can be added to a sound script, and the game will randomly select one of them to play when the sound is triggered.

.. code-block:: zedscripts

   module yourModule {
     sound yourSound {
       category = Animal,
       loop = true,
       is3D = true,
       clip {
         file = media/sound/RideOfTheValkyries.ogg,
         distanceMin = 20,
         distanceMax = 650,
         reverbFactor = 0.1,
         volume = 0.7,
       }
     }
   }


Hierarchy
---------

This block can be a child of the following blocks:

- :ref:`module <scripts-module>`
- :ref:`template <scripts-template>`
- :ref:`vehicle <scripts-vehicle>`

This block can have the following child blocks:

- :ref:`clip <scripts-clip>`



ID
--

This block can have an ID.

:Optional: False

:Can have spaces: False

:No ID for parents:    :ref:`template <scripts-template>` | :ref:`vehicle <scripts-vehicle>`


Parameters
----------

.. _scripts-sound-alarm:

.. attribute:: alarm
   :noindex:

:Type: array of string, separator: `` ``

No description provided.


.. _scripts-sound-alarmloop:

.. attribute:: alarmLoop
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-sound-backsignal:

.. attribute:: backSignal
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-category:

.. attribute:: category
   :noindex:

:Type: string

Unclear what this parameter is for.


.. _scripts-sound-engine:

.. attribute:: engine
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-enginestart:

.. attribute:: engineStart
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-engineturnoff:

.. attribute:: engineTurnOff
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-handbrake:

.. attribute:: handBrake
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-horn:

.. attribute:: horn
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-ignitionfail:

.. attribute:: ignitionFail
   :noindex:

:Type: :abbr:`Unknown (Not yet documented.)`

No description provided.


.. _scripts-sound-ignitionfailnopower:

.. attribute:: ignitionFailNoPower
   :noindex:

:Type: string

No description provided.


.. _scripts-sound-is3d:

.. attribute:: is3D
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Whenever this is set to ``false``\ , the distance to the sound will not impact its volume. This parameter doesn't impact the sound directionality.


.. _scripts-sound-loop:

.. attribute:: loop
   :noindex:

:Type: :abbr:`boolean (Specifies a boolean value ('true' or 'false') which is case-insensitive.)`

Whether the sound should loop or not. The sound plays until turned off manually via Lua code or the emitter is destroyed.


.. _scripts-sound-master:

.. attribute:: master
   :noindex:

:Type: string

:Default: ``Primary``

:Allowed values:    ``Ambient`` | ``Music`` | ``Primary`` | ``VehicleEngine``

Links the sound to a sound handling setting, which controls the volume of all sounds linked to it. This doesn't seems to be working properly, as some methods that call sounds will simply not take into account the current sound settings. You can find a relevant request about this issue on the #mod_portal channel of the official Discord `here <https://discord.com/channels/136501320340209664/1476602902607954043/1505634480939860119>`_.


.. _scripts-sound-maxinstancesperemitter:

.. attribute:: maxInstancesPerEmitter
   :noindex:

:Type: :abbr:`integer (Specifies an integer value.)`

Specifies how many of this sound the sound emitter can play at the same time.


