<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/ion-n6-reverse.svg">
  <img src="images/ion-n6-signature.svg" width="232" alt="Ion N6 by Coulomb">
</picture></p>
<p align="center"><strong>Embedded vision and on-device inference</strong><br>Designed by Anas Wagih</p>
<p align="center"><a href="docs/Ion-N6-Datasheet.pdf">Datasheet · Rev 12</a> · <a href="docs/Ion-N6-Schematics.pdf">Schematics</a> · <a href="enclosure/">Enclosure</a> · <a href="LICENSE">CERN-OHL-S-2.0</a></p>

<p align="center"><img src="images/ion-n6-hero.png" alt="Black Ion N6 board showing the processor, camera connector and USB-C port" width="680"></p>

# Ion N6 by Coulomb

Ion N6 is a 57 × 35 mm development board built around the STM32N657. It connects a two-lane CSI-2 camera to an Arm Cortex-M55 processor and Neural-ART accelerator. A parallel RGB port drives a display, while the onboard microphone and motion sensors support audio and movement projects.

**Coulomb Team** · **Datasheet Rev 12** · **Six schematic sheets**

Start with the [engineering index](docs/Ion-N6-Schematics.pdf). Follow the section codes to trace a circuit, or use the J5 table to map an expansion contact to its STM32N6 ball.

| Component side · J1 camera | Underside · J2 display |
| :---: | :---: |
| ![Ion N6 front with USB-C on the left](images/assembled-top.png) | ![Ion N6 rear with the Coulomb mark and LCD connector on the left](images/assembled-bottom.png) |

## Start here

| Task | Files and datasheet pages |
| --- | --- |
| Connect a camera or LCD | [Hardware datasheet](docs/Ion-N6-Datasheet.pdf) · pinouts on pp. 14–15, panel and camera selection on pp. 49–51 |
| Design a case | [Mechanical drawings and connector clearances](docs/Ion-N6-Datasheet.pdf#page=47) · pp. 47–48 |
| Read the sensors | [Arduino IMU driver and integration notes](firmware/arduino/) · pp. 18 and 52–53 |
| Bring up a board | [Six schematic sheets](docs/Ion-N6-Schematics.pdf) · SWD, USB and power on pp. 17 and 54 |

## Hardware

```text
IMX335 camera ── CSI-2 ──> STM32N657 ── RGB565 ──> LCD
                               │
                               ├── Neural-ART inference
                               ├── Shared octal XSPI ──> NOR flash + PSRAM
                               └── USB HS / PDM microphone / motion sensors
```

| Subsystem | Design |
| --- | --- |
| Processor | STM32N657I0H3Q · Arm Cortex-M55 · Neural-ART accelerator |
| Memory | 32 MiB boot NOR and 64 MiB PSRAM on shared octal XSPI |
| Camera | J1 · two CSI-2 data lanes and clock · target module ST B-CAMS-IMX (Sony IMX335) |
| Display | J2 · RGB565 · target panel Adafruit 1680, 800 × 480 · TPS923610 backlight set to 40 mA nominal by R37 (5 Ω) |
| Connectivity | USB-C USB 2.0 HS, SWD and GPIO expansion |
| Audio and sensing | MP34DT05TR-A PDM microphone · LSM6DSL IMU · MMC5603NJ magnetometer |
| PCB | 57.00 × 35.00 mm · 8-layer FR-4 · 1.6 mm · ENIG |

With the component side up and USB-C on the left, both flex cables enter from the right. Flip the board to reach J2. BOOT0 has a 10 kΩ pull-down at R40.

## Inside Ion N6

| Board assembly | Processor and connectors |
| :---: | :---: |
| [![Top and bottom populations separated from the PCB](images/exploded-assembly.png)](images/exploded-assembly.png) | [![Processor, memory and connectors raised above their land patterns](images/exploded-packages.png)](images/exploded-packages.png) |

Signal red highlights the processor, memory and sensors. Ivory identifies connectors and dark red marks selected power components. These are exploded CAD illustrations. Use the assembled views above to identify the connectors.

## Printable enclosure

<a href="enclosure/"><img src="enclosure/renders/case.png" alt="Ion N6 enclosure with two integral button arms and cut-through lettering" width="580"></a>

The 64 × 43 × 16.8 mm case prints in two parts. Integral arms press RESET and USER, and a side opening accepts the battery lead. Upper and lower service openings expose the camera and LCD latches, while four M1.6 through-bolts locate the board. [Print files, renders and assembly guide](enclosure/)

## Read the schematics

Browse the [six-page circuit reference](docs/Ion-N6-Schematics.pdf) or open the [schematic sources](hardware/) in KiCad. Keep the symbol libraries and page template alongside the sheets.

| Sheet | Circuit | Start here |
| :--- | :--- | :--- |
| [00](docs/Ion-N6-Schematics.pdf#page=1) | Engineering index | Signal paths and sheet navigation |
| [01](docs/Ion-N6-Schematics.pdf#page=2) | STM32N6 and memory | U2, clocks, BOOT0, octal NOR and PSRAM |
| [02](docs/Ion-N6-Schematics.pdf#page=3) | Camera and connectors | J1, J2, CN1, FH1, CSI filters and backlight |
| [03](docs/Ion-N6-Schematics.pdf#page=4) | Power and USB-C | Charging, source selection and regulated rails |
| [04](docs/Ion-N6-Schematics.pdf#page=5) | Sensors and controls | Microphone, IMU, magnetometer, buttons and RGB LED |
| [05](docs/Ion-N6-Schematics.pdf#page=6) | UART and expansion | J5 signals and MCU ball assignments |

The schematics passed electrical rules checking. All 219 nets and 762 pin connections match the previous revision. Camera and USB signal quality, supply sequencing and thermal margins still need bench testing.

## Programming and sensors

Use the board’s SWD connector and development boot access for initial bring-up. Persistent firmware goes in the external octal NOR. A USB updater requires a compatible bootloader to be provisioned first. The schematic PDF documents the programming connector and boot signals.

The onboard IMU uses the 7-bit I²C address `0x6B`. Its identity register returns `0x6A`. Coordinate access to the shared sensor bus when streaming from the camera. See the [driver notes](firmware/arduino/README.md).

## License

The Ion N6 schematics are published under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal](LICENSE). See the [notices](NOTICE.md) for attribution.
