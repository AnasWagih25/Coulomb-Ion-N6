<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/atom-n6-reverse.svg">
  <img src="images/atom-n6-signature.svg" width="232" alt="Atom N6 by Coulomb">
</picture></p>
<p align="center"><strong>Embedded vision and on-device inference</strong><br>Designed by Coulomb</p>
<p align="center"><a href="docs/Atom-N6-Datasheet.pdf">Datasheet · Rev 13</a> · <a href="docs/Atom-N6-Schematics.pdf">Schematics</a> · <a href="enclosure/">Enclosure</a> · <a href="LICENSE">CERN-OHL-S-2.0</a></p>

<p align="center"><img src="images/atom-n6-hero.png" alt="Black Atom N6 board showing the processor, camera connector and USB-C port" width="680"></p>

# Atom N6 by Coulomb

Atom N6 is a 57 × 35 mm development board built around the STM32N657. It connects a two-lane CSI-2 camera to an Arm Cortex-M55 processor and Neural-ART accelerator. A parallel RGB port drives a display, while the onboard microphone and motion sensors support audio and movement projects.

**Coulomb Team** · **Datasheet Rev 13** · **Six schematic sheets**

Start with the [engineering index](docs/Atom-N6-Schematics.pdf). Follow the section codes to trace a circuit, or use the J5 table to map an expansion contact to its STM32N6 ball.

| Component side · J1 camera | Underside · J2 display |
| :---: | :---: |
| ![Atom N6 front with USB-C on the left](images/assembled-top.png) | ![Atom N6 rear with the Coulomb mark and LCD connector on the left](images/assembled-bottom.png) |

## Start here

| Task | Files and datasheet pages |
| --- | --- |
| Connect a camera or LCD | [Hardware datasheet](docs/Atom-N6-Datasheet.pdf) · pinouts on pp. 14–15, panel and camera selection on pp. 49–51 |
| Design a case | [Mechanical drawings and connector clearances](docs/Atom-N6-Datasheet.pdf#page=47) · pp. 47–48 |
| Read the sensors | [Arduino IMU driver and integration notes](firmware/arduino/) · pp. 18 and 52–53 |
| Bring up a board | [Six schematic sheets](docs/Atom-N6-Schematics.pdf) · SWD, USB and power on pp. 17 and 54 |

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

## Inside Atom N6

| Board assembly | Processor and connectors |
| :---: | :---: |
| [![Top and bottom populations separated from the PCB](images/exploded-assembly.png)](images/exploded-assembly.png) | [![Processor, memory and connectors raised above their land patterns](images/exploded-packages.png)](images/exploded-packages.png) |

The left view separates both component layers from the board. The right view lifts the processor, memory, USB-C, battery and camera connectors. Use the assembled views for part locations.

## Facet enclosure

<p align="center"><a href="enclosure/facet/"><img src="enclosure/facet/renders/assembled.png" alt="Atom N6 in the signal red and carbon Facet case" width="650"></a></p>

Facet 3010 keeps the fan inside a flat graphite lid. The red carrier directs air onto the processor and out through the side vents. The three pieces measure 64 × 43 × 28.6 mm together. Use a separate protected 5 V fan supply.

| USB-C and battery access | Inside the case |
| :---: | :---: |
| ![Port view](enclosure/facet/renders/ports.png) | [![Exploded case view](enclosure/facet/renders/exploded.png)](enclosure/facet/) |

**[Print and assembly guide](enclosure/facet/)** · [Face](enclosure/facet/face.step) · [Tray](enclosure/facet/tray.step) · [Lid](enclosure/facet/lid.step) · [Fit checks](enclosure/facet/fit.json)

The guide and gallery show the D32 fit study. Check the connector, button and component clearances on your board revision before printing. [Earlier cases](enclosure/#earlier-cases)

## Read the schematics

Browse the [six-page circuit reference](docs/Atom-N6-Schematics.pdf) or open the [Atom N6 project](hardware/Atom%20N6.kicad_pro) in KiCad. Keep the symbol libraries and page template alongside the sheets.

| Sheet | Circuit | Start here |
| :--- | :--- | :--- |
| [00](docs/Atom-N6-Schematics.pdf#page=1) | Engineering index | Signal paths and sheet navigation |
| [01](docs/Atom-N6-Schematics.pdf#page=2) | STM32N6 and memory | U2, clocks, BOOT0, octal NOR and PSRAM |
| [02](docs/Atom-N6-Schematics.pdf#page=3) | Camera and connectors | J1, J2, CN1, FH1, CSI filters and backlight |
| [03](docs/Atom-N6-Schematics.pdf#page=4) | Power and USB-C | Charging, source selection and regulated rails |
| [04](docs/Atom-N6-Schematics.pdf#page=5) | Sensors and controls | Microphone, IMU, magnetometer, buttons and RGB LED |
| [05](docs/Atom-N6-Schematics.pdf#page=6) | UART and expansion | J5 signals and MCU ball assignments |

The schematics passed electrical rules checking. All 219 nets and 762 pin connections match the previous revision. Camera and USB signal quality, supply sequencing and thermal margins still need bench testing.

## Programming and sensors

Use the board’s SWD connector and development boot access for initial bring-up. Persistent firmware goes in the external octal NOR. A USB updater requires a compatible bootloader to be provisioned first. The schematic PDF documents the programming connector and boot signals.

The onboard IMU uses the 7-bit I²C address `0x6B`. Its identity register returns `0x6A`. Coordinate access to the shared sensor bus when streaming from the camera. See the [driver notes](firmware/arduino/README.md).

## License

The Atom N6 schematics are published under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal](LICENSE). See the [notices](NOTICE.md) for attribution.
