# Rugged Protective Case V2 — approved design direction

**Status:** Mechanical interface prototype, not final camera case.  
**Printer:** Creality K2 SE. No battery measurements required for this stage.

The enclosure direction combines rounded corners, a ribbed matte-black shell, removable hinged lid with mechanical latch, and interchangeable colored inserts. The reference is inspiration for the general protective-case form; the individual modular architecture is our own design.

## Approved modular architecture

- Separate baseplate; no adhesive. Front fixed retaining lip, lateral guides, and removable rear keeper.
- Local dovetail per grid unit, with enlarged drop-in relief and 10 mm slide travel. No need to slide adjacent modules out of the way.
- Shared rear keeper both retains the baseplate (rear stop) and blocks the insert release direction.
- No adhesive, magnet, or individual fastener for each insert.
- Individual 1U / multi-unit inserts, split trays and full trays are planned to use the same pitch. Prototype pitch is 24 mm; **not** final product dimensions.
- The keeper prototype uses two M3 fasteners and captive nuts, a design decision for testing positive retention. This is a shared mechanical lock, not yet tool-free. Thumb screws or a printed clip alternative can be evaluated later.

![Assembly and dovetail cross-section](assets/assembly-guide.svg)

## Independent tasks

| Stage | Deliverable | Status |
|---|---|---|
| V2 plan | Rugged shell, separate insert plate, 1U / 2U grid | Approved direction documented |
| Interface prototype | 3U carrier, baseplate, shared rear keeper, dummy modules | CAD/STL complete |
| Fit and retention experiments | 0.20 / 0.30 / 0.40 mm per-side XY | Physical test pending |
| Product styling | Open, closed and exploded Blender concept | Done |
| Hinge and outer latch | Replaceable-pin hinge, rotary hook and over-center quick-release coupons | CAD/STL complete; physical test pending |
| Parametric final outer shell | Ribbed shell, lid and optional padding | Awaiting dimensions and interface tests |
| Camera-specific inserts | Sony, SD, later other cameras | Awaiting measurements |

Design starting points for the final case: shell walls 2.5–3 mm, ribs 2–3 mm, replaceable hinge pin, mechanical flip latch, optional EVA padding and gasket (no waterproof claim). PETG candidate for production, PLA/PETG for fit tests. These are unvalidated assumptions.

## Files

- [Assembly guide](assets/assembly-guide.svg)
- [Editable OpenSCAD](cad/modular-dovetail-prototype.scad)
- [Physical test protocol and STL links](prototypes/fit-test.md)

The V1 fit coupon remains available in the parent project. This V2 prototype tests a different mechanism, so its own tolerance test is required.


## Closure prototype and product concept — iteration 2

![Rugged V2 open concept](assets/renders/rugged-v2-open.jpg)

![Rugged V2 closed concept](assets/renders/rugged-v2-closed.jpg)

Rendered in Blender as a styling exploration (six placeholder modules, slate/green inserts, dark ribbed shell, ochre shared keeper, two hinges). The front latch in the render is a stylized external part, not the actual rotary-hook test coupon. No enclosure or camera-specific dimensions have been finalized. [Reproducible render script](assets/renders/render-concept.py).

![Hinge and rotary hook schematic](assets/closure-mechanisms.svg)

- [Closure test protocol and five printable STL links](prototypes/closure-test.md).
- [Hinge model](cad/closures/hinge-test.scad): three interlocking knuckles, replaceable M3 pin.
- [Rotary hook model](cad/closures/rotary-latch-test.scad): rotation captures/releases keeper, separate safety screw prevents unintended rotation. A quick-release over-center compression latch remains a candidate for later development.
- Five STL meshes passed closed-edge checks and positive volume. 13 hinge and 7 hook nominal sampled overlap checks passed. [Validation source](cad/closures/validate.py). Physical fit, retained load, actual hardware, and slicer settings remain to be tested.

Next: physical dovetail/hinge/latch tests and outer shell CAD once camera requirements determine the dimensions.


## Iteration 3 — exploded product view and quick-release latch

![Rugged V2 exploded concept](assets/renders/rugged-v2-exploded.jpg)

Blender styling model shows the lid, shared rear keeper, six placeholder insert modules, removable baseplate with local dovetail rail heads, outer shell and symbolic hardware. Rail proportions are deliberately exaggerated for clarity; the image is not dimensioned production CAD. [Reproducible exploded render script](assets/renders/render-exploded.py).

![Over-center tool-free actuation concept](assets/quick-release-mechanism.svg)

The quick-release prototype uses a lever, slotted draw link, closed stop and keeper. It requires M3 assembly hardware and a controlled compliant fixture; after assembly there is no safety screw to remove during the intended opening sequence. Retention relies on preload and must be tested. No rated force, splash seal or transport protection is assumed.

- [Quick-release fit-test instructions and four STL links](prototypes/quick-release-test.md).
- [Parametric OpenSCAD source](cad/quick-release/overcenter-latch.scad).
- [Digital checks](cad/quick-release/validate.py): four meshes passed closed-edge/positive-volume checks; 24 sampled intersections had zero positive-volume overlap. The nominal motion model used up to 0.25 mm compliant keeper movement across dead center. Physical testing, actual hardware head clearance and continuous release remain pending.

There are now 16 V2 prototype STL files (7 modular interface, 5 hinge/rotary hook, 4 quick-release). V1 and the earlier latch remain available. Next integrate the chosen mechanical components after fit/retention tests and measured battery/card requirements. Evaluate a tool-free shared baseplate keeper separately if desired.
