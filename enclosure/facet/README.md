# Facet · Ion N6

<p align="center"><img src="renders/assembled.png" width="660" alt="Ion N6 with a signal red C+ face and carbon black tray"></p>

**64 × 43 × 16.8 mm** shell · **2 prints** · **4 screws** · **about 15 g** of solid PETG

The faceplate carries two flexible keys and the Coulomb mark. Five slots vent the processor area. The tray leaves the debug connector and display latch accessible from below. Both ribbons exit the same end, opposite USB-C. The battery, camera and display stay outside.

[Faceplate](face.step) · [Tray](tray.step) · [Assembled reference](assembly.step) · [Dimensions](dimensions.json) · [Fit report](fit.json) · [Editable design](facet.py)

## Print one of each

| Part | Position on the bed | What to check in the slicer |
| --- | --- | --- |
| [Face](face.step) | C+ side down, push bosses up | Two free button slots, two small stop shelves per key, open R and U marks |
| [Tray](tray.step) | Nut pockets down, supports up | Four open nut pockets, clean bridges, clear vents |

<p align="center"><img src="renders/print.png" width="490" alt="Both parts separately in print orientation with interior features facing up"></p>

Import the parts separately in millimetres at 100% in a STEP-capable slicer. Both files are oriented for printing. Keep the assembled reference out of the print job. Use ordinary nonconductive PETG, especially for the flexible face. Both pieces can be the same colour.

Start with a 0.4 mm nozzle, 0.20 mm layers, three walls, four top and bottom layers and 15–20% infill. Allow 100 × 100 mm of bed per part. Preview with supports off. Check the short bridges over the nut pockets and button stops. Keep supports out of the moving slots. Adjust first-layer compensation if the 0.64 mm stencil strokes or the 0.78 mm side gaps close up. Each arm is 1.20 mm thick.

The two closed solids total 11.64 cm³. At an assumed density of 1.27 g/cm³ that is 14.8 g of solid PETG. Actual consumption depends on the slicer, material and brim. The 16.8 mm height excludes screw heads, headers and cables.

## Assembly

<p align="center"><img src="renders/exploded.png" width="530" alt="Red face, Ion N6 and black tray separated vertically in assembly order"></p>

1. Disconnect all power. Prepare four **M1.6 × 16 mm** fully threaded machine screws with low heads up to 3.8 mm across, and four **M1.6 hex nuts**, nominally 3.2 mm across flats and 1.3 mm thick. Use under-head screw length. Earlier 20 mm fasteners can protrude through this tray.
2. Check that each screw clears its printed bore. Seat the nuts in the outside pockets of the black tray. Hold them with removable tape while turning the tray over.
3. Set the board on the four supports, with USB-C on the left, the battery socket along the far edge and the narrow camera connector facing up. Align every mounting hole. Check the fit without force.
4. Lower the red face straight down over the headers. Start all four screws from the top. Tighten diagonally until snug. Stop if the seam stays open, a screw projects below the tray or the board bows.
5. Test each button unpowered. Check switch continuity at rest, while pressing and after release. Each switch should close only while its own key is pressed. Check cable seating before applying power.

## Controls

![Installed front with the control arms, GPIO rows and camera window](renders/controls.png)

Press the **left tip** of either arm next to its letter. **R** operates RESET. **U** operates the firmware-defined USER input. The letters stay fixed. The small round opening above the C+ mark exposes the status LED. The other round opening beside the grille serves the microphone.

The calculated gap above each actuator is 0.31 mm. The travel stops sit 0.70 mm below the arms. Print dimensions and screw tension affect this clearance. If either switch stays pressed, remove the lid and inspect the bosses, thin slots and seating surfaces.

## Plug and ribbon access

| USB-C and battery | Camera above and display below |
| :---: | :---: |
| ![USB and JST openings](renders/ports.png) | ![Shared ribbon exit end](renders/ribbons.png) |

With power off, insert the battery plug straight through the side aperture. Verify CN2 pin 1 is VBAT and pin 2 is GND. Confirm polarity on the actual lead. Allow room outside for the wire bend and removal.

Open each ribbon latch from the cable side. Feed the flex straight in, check pin 1 and the contact face, then close the latch evenly. J1 uses bottom contacts. Leave slack and support the board while turning it over to connect J2. Remove the face or tray for easier access if needed. Avoid forcing the latch with a tool.

| Display service opening | Underside and nut recesses |
| :---: | :---: |
| ![Underside aligned with USB-C on the right](renders/display.png) | ![Bottom oblique view](renders/underside.png) |

## Nominal CAD checks

| Feature | Measured or specified value |
| --- | --- |
| Mount rectangle | 51.95 × 31.15 mm, four printed Ø2.10 mm bores |
| Header windows | 30.95 × 4.15 and 41.11 × 4.15 mm |
| USB-C | 13.50 × 7.50 mm plug gauge, 0.95 mm minimum clearance to case |
| Battery | 9.00 × 6.50 mm plug gauge, 0.61 mm minimum clearance |
| Camera | 16.30 mm opening, 11.55 mm straight flex gauge, 0.425 mm minimum clearance to vertical service gauge |
| Display | 26.50 mm main opening, 26.32 mm locally between nut collars, 0.42 mm minimum clearance to service gauge |
| Board fit | 158 component envelopes checked, 0.31 mm at switches, 0.61 mm minimum elsewhere |
| Shells | Two separate valid solids, no overlap, both print files reimported and checked |

The [fit report](fit.json) uses the assembled coordinates and the modeled component and service envelopes. Straight gauges do not capture every plug, fingertip, cable bend or moving latch. These are CAD results. The design still needs a physical fit test, button cycling and temperature checks. The case is ventilated and provides no liquid or dust seal.

## Adapt the design

Run `python3 facet.py` with CadQuery 2.8.0 to regenerate both parts, the case assembly and the dimension report in `build/`. The origin is on the tray exterior beneath the centre of the mounting rectangle. Positive X points to the ribbon exits, positive Y toward the battery edge. The [board drawings](../../docs/Ion-N6-Datasheet.pdf#page=47) use a different datum. Recheck clearances after changes. The fit report covers this release only.

Coulomb Team · Designed by Anas Wagih · Facet revision 01
