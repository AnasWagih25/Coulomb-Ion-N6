# Facet 3010 for Atom N6

> **Fit study for the earlier D32 board.** The CAD files, renders and fit results predate the [revision 14 prototype](../docs/Atom-N6-Datasheet.pdf#page=47). Check the CN2 housing and cable bend, U28 height, USB-C access, buttons and both ribbon paths before printing. Power the fan separately.

![Assembled case](facet/renders/assembled.png)

Facet 3010 keeps the fan inside a flat graphite lid. The red carrier directs air onto the processor and out through the side vents. The three pieces measure 64 × 43 × 28.6 mm together. Use a separate protected 5 V fan supply.

**[Print and assembly guide](facet/)** · [Face](facet/face.step) · [Tray](facet/tray.step) · [Lid](facet/lid.step) · [Fit checks](facet/fit.json)

| Controls and intake | Camera and LCD exits |
| :---: | :---: |
| ![Top controls](facet/renders/controls.png) | ![Ribbon exits](facet/renders/ribbons.png) |
| **Display side** | **Underside** |
| ![Display side](facet/renders/display.png) | ![Tray and fasteners](facet/renders/underside.png) |
| **USB and battery access** | **Three printed pieces** |
| ![USB end](facet/renders/ports.png) | ![Print orientations](facet/renders/print.png) |

![Assembly order](facet/renders/exploded.png)

## Earlier cases

For the [previous two-piece Facet](https://github.com/CoulombOS/Coulomb-Ion-N6/tree/0db7fc1/enclosure/facet), use its matching face, tray and 16 mm screws. The new lid requires the 3010 carrier, tray and 25 mm screws.


For replacement parts, the original rounded case remains in `cad/`, `print/`, `renders/` and `source/` with its own `fit.json`. [Original assembly guide and parts](https://github.com/CoulombOS/Coulomb-Ion-N6/tree/6a3c57528d2a4b3ab967b425ef49c33851b74906/enclosure). Keep the original 20 mm fasteners and shells together. The two revisions use different fastener seats and mating edges.
