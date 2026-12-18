# Atom N6 onboard IMU

The installed core still uses the original library and namespace names. Use this header with the Helios Arduino core and its sensor-bus Wire implementation. Replace the installed HeliosBoard library’s src/HeliosMotion.h with this version for the Atom N6 prototype documented in [revision 14](../../docs/Atom-N6-Datasheet.pdf). Include HeliosMotion.h in the sketch, construct a Helios::MotionSensor and check begin() before calling read(sample).

Check SWD and power first. Qualify the ISSI quad NOR loader and Infineon octal RAM setup separately before running from external memory.

The driver addresses the onboard LSM6DSL at 7-bit 0x6B. Its WHO_AM_I register (0x0F) returns 0x6A. The stock B-CAMS-IMX module’s IMU uses address 0x6A. Use the previous driver for older Helios boards with SA0 grounded. The current Helios Arduino camera-preview implementation reserves the sensor I²C controller after preview starts. Simultaneous preview and motion reads require coordinated bus access in that firmware.
