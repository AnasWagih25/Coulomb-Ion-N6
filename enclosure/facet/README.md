# Facet 3010 • flush intake

> **Fit study for the earlier D32 board.** The CAD files, renders and fit results predate the [revision 14 prototype](../../docs/Atom-N6-Datasheet.pdf#page=47). Check the CN2 housing and cable bend, U28 height, USB-C access, buttons and both ribbon paths before printing. Power the fan separately.

**Atom N6 D32 · 17 December 2026 · Engineering fit study**

<p align="center"><img width="670" src="renders/assembled.png" alt="Graphite lid with flush diagonal air slots and an inset C+ mark above a red exhaust band and black tray"></p>

The 30 mm fan sits inside the shell. Four pins locate the frame on the red deck. The lid traps it vertically and isolates the intake from the board compartment. Four screws enter from the bottom. The grille, controls and C+ inlay stay within one flat top surface.

**[Assembly STEP](assembly.step)** · [Tray](tray.step) · [Red carrier](face.step) · [Lid](lid.step) · [Model](facet.py) · [Fit results](fit.json)

| Property | Nominal design |
|---|---|
| Envelope | 64 × 43 × 28.6 mm with fan, excluding leads and feet |
| Fan | 30 × 30 × 10 mm, 25 mm square pitch, assumed 2.9 mm bores |
| Retention | Four Ø2.28 mm tapered pins, 2.6 mm insertion, 0.6 mm ceiling gap and 0.24 mm gap to intake lip |
| Intake | Seven diagonal vents, 352 mm² clear over the 26 mm outlet |
| Exhaust | Twenty slots of 2.8 × 5.38 mm, 301 mm² combined, plus lower grille and port openings |
| Case screws | Four M1.6 × 25 mm fully threaded machine screws, low heads up to 3.8 mm diameter and 1.5 mm high |
| Captive nuts | Four M1.6 hex nuts, 3.2 mm across flats, 1.3 mm thick |
| Optional sink | Six straight fins, 10 × 10 × 4 mm, 0.2 mm insulating thermal bond |

The STEP assembly uses a solid fan envelope, board fasteners and an optional cooler. The renders add the populated board and illustrative rotor. The rotor, wiring, connectors and tolerances must be checked physically. Fan screws supplied with the motor are unused.

## Gallery

| Controls and intake | Camera and LCD exits |
| :---: | :---: |
| ![Top controls](renders/controls.png) | ![Ribbon exits](renders/ribbons.png) |
| **Display side** | **Underside** |
| ![Display side](renders/display.png) | ![Tray and fasteners](renders/underside.png) |
| **USB and battery access** | **Three printed pieces** |
| ![USB end](renders/ports.png) | ![Print orientations](renders/print.png) |

![Assembly order](renders/exploded.png)

## Printing and inspection

The three part files are already oriented for printing. Print tray floor down, red carrier skirt down, lid top down. The red C+ rises from the carrier through a matching lid opening. Use an insulating material qualified for the measured temperatures under sustained clamping load. Start with a 0.4 mm nozzle, 0.2 mm layers and a fit coupon for the pins, sliding nuts, cable eye, logo and bores. Use removable supports under the carrier deck and inspect all bridges and captive nut slots. Clear the flexures, deburr the holes and remove debris. No print or thermal life test has been completed.

<p align="center"><img width="440" src="renders/exploded.png" alt="Lid, fan, red carrier, PCB and tray separated vertically"></p>

## Assembly

1. Disconnect both supplies. Compare the actual [Micro Ohm fan](https://microohm-eg.com/cooling-fan-5v-for-raspberry-pi-3010-3x3-cm2/) with the frame, bore, rotor and cable gauges. Use the correct screw length measured from under the head. Insert each nut sideways from the center of the lid into the slot in its corner post. Confirm seating and thread engagement without bottoming.
2. Place the PCB USB-C left in the tray. Connect and latch the camera ribbon with the upper parts removed. Use the lower opening for the display latch. Leave tall headers out. Check the actual flex bends and plug clearance. The microphone is in the air stream.
3. If used, attach the small sink to U2 with its channels along the length of the board. Keep the insulating bond and metal clear of adjacent parts. Keep U33 and U34 uncovered. The bare-chip option omits the sink and film.
4. Lower the red deck straight down over the board. Seat the fan on all four pins, with airflow into the deck and outlet toward U2. Use a narrow tie under the red bridge to strain-relieve the lead and exit through the adjacent lid notch. Avoid the blade path and leave a small service loop outside.
5. Fit the lid over the logo and plungers. Check the motor frame is captive. Keep the rotor clear of the inlet lip, including when displaced or vibrating. Reject excessive play or bowing. While supporting all three sections, insert the four screws from below. Tighten diagonally until the seams close without force. Do not clamp the fan bearings or bow the board.
6. Press the free end of each key with power off. One mark indicates RESET and two indicate USER. Confirm both release independently with a meter. Static switch gap is 0.311 mm. The separate flexure stops have a 0.45 mm gap at their own location. Measure actual tip travel. Check for binding, creep and fatigue.
7. Power the fan first from an independent protected 5 V supply. Do not use raw USB, a GPIO or 3.3 V. Verify polarity, start current and direction. Leave space below the tray and around the intake and exhausts. Keep battery cells away from hot exhaust.

## Cooling and service

[Micro Ohm](https://microohm-eg.com/cooling-fan-5v-for-raspberry-pi-3010-3x3-cm2/) gives 7,000 RPM ±10% and 90 mA maximum operating current. Delivered airflow against the case pressure, start and jam currents and bearing life remain unknown. The two-wire motor has no speed feedback to Atom N6. Measure flow, power, temperatures, noise and vibration with the actual camera and display. Check both cooler configurations, blocked vents, loss of fan power and hot restart under controlled supervision. This engineering grille carries no finger-protection or ingress rating. The PCB has no fan-failure interlock.

## Reproducibility

Run `python facet.py` then `python verify.py` in this directory with CadQuery 2.8. The digital fit uses the stepped 57 × 35 mm outline, 211 component envelopes, four board bores, the fan frame, fasteners, cooler and six static access gauges. J1 latch service assumes the upper parts are removed. The bondline touches U2 intentionally. The results exclude dimensional variation, moving harnesses, board flex and fatigue.
