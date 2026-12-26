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
- The initial keeper uses two M3 fasteners and captive nuts. A tool-free push-turn bayonet keeper alternative is now available as a separate test prototype (see iteration 4); the original remains as a fallback.

![Assembly and dovetail cross-section](assets/assembly-guide.svg)

## Independent tasks

| Stage | Deliverable | Status |
|---|---|---|
| V2 plan | Rugged shell, separate insert plate, 1U / 2U grid | Approved direction documented |
| Interface prototype | 3U carrier, baseplate, shared rear keeper, dummy modules; tool-free bayonet alternative | CAD/STL complete; physical testing pending |
| Fit and retention experiments | 0.20 / 0.30 / 0.40 mm per-side XY | Physical test pending |
| Product styling | Open, closed and exploded Blender concept | Done |
| Hinge and outer latch | Replaceable-pin hinge, rotary hook and over-center quick-release coupons | CAD/STL complete; physical test pending |
| Parametric outer shell | Ribbed shell and integrated hinge for Sony 3U; compact latch and padding pending | CAD fit prototype |
| Camera-specific inserts | Sony NP-FW50 and full-size SD | 3U fit prototype ready; real measurements/tests pending |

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

There are now 16 V2 prototype STL files (7 modular interface, 5 hinge/rotary hook, 4 quick-release). V1 and the earlier latch remain available. Next integrate the chosen mechanical components after fit/retention tests and measured battery/card requirements. The tool-free shared baseplate keeper prototype is documented below.


## Iteration 4 — tool-free bayonet keeper

![Tool-free keeper concept with one key seated, one lifted](assets/renders/bayonet-keeper-prototype.jpg)

Actual prototype meshes visualized in Blender. A new 86 × 52 mm carrier and matching rear bar reuse the existing dovetail baseplate and inserts. Two removable printed T-keys, each biased upward by a flexible split washer, use a keyed cross recess to prevent reverse rotation unless depressed. No glue or metal screws in this keeper variant. The split washer requires appropriate flexible material and physical rebound testing.

![Bayonet release and locking principle](assets/bayonet-assembly.svg)

- [Tool-free keeper test guide and four new STL links](prototypes/tool-free-keeper-test.md).
- [Editable OpenSCAD model](cad/tool-free/bayonet-keeper.scad).
- [Digital validation source](cad/tool-free/validate.py): four closed-edge/positive-volume STL checks and 27 sampled compatibility/retention checks passed. These are nominal geometric checks, not proof of spring behavior, retention force or fatigue.
- [Prototype mesh render source](assets/renders/render-bayonet.py).

The original M3-fastened keeper remains available; appropriate thumb screws are a simpler alternative if flexible washer performance is inadequate. No final lid clearance, enclosure seal, or physical retention is established. There are now **20 V2 prototype STL files** (7 original interface, 5 hinge/rotary hook, 4 quick-release latch, 4 bayonet keeper). Next: physical fit/retention validation, determine camera-specific requirements and enclosure dimensions, then integrate the chosen mechanisms into full case CAD.


## Iteration 5 — Sony A6000 / NP-FW50 hybrid fit prototype

![Sony FW50 3U prototype render](assets/renders/sony-fw50-hybrid-prototype.jpg)

First camera-specific master: 2 NP-FW50 batteries + 4 full-size SD cards, on a 24 mm pitch with dual short dovetails, separate baseplate and shared tool-free bayonet keeper. Approximate closed envelope 89.2 × 98 × 49.5 mm excluding protruding hardware and future latch. 3U is the exported/tested configuration; larger capacity is parametric. The render uses nominal rectangular device envelopes, not scanned batteries/cards.

- [Print and fit guide, STL links and hardware](prototypes/sony-fw50-test.md).
- [Shallow battery fit gauge](exports/sony-fw50/fw50-fit-gauge.stl): print this first.
- [Editable OpenSCAD master](cad/sony-fw50/sony-fw50-master.scad) and [validation script](cad/sony-fw50/validate.py).
- [Render source](assets/renders/render-sony-fw50.py).

Nine additional printable STLs (29 V2 total); basic closed-edge/positive-volume checks and 27 sampled intersection checks passed. Actual battery clearance, washer preload and hinge fit remain untested. **The compact front latch, lid retainer, and opening stop are not integrated.** Do not use this prototype to transport equipment yet.


## Sony lid retainer — modular padding fit prototype

![Sony lid retainer](assets/renders/sony-fw50-retainer.jpg)

A revised 3U lid, screw-retained plate and three removable TPU pads limit nominal device lift without adhesive or assumed preload. The shell and insert system are unchanged. Four new STL exports and 24 sampled geometry checks passed; actual print fit, hardware, elastic retention and transport remain unverified. [Print and test guide](prototypes/sony-retainer-test.md) · [OpenSCAD master](cad/sony-retainer/retainer.scad). The compact latch remains a separate [v0.4 test coupon](prototypes/sony-flex-v04-test.md); hinge stop and final integration are pending.


## Sony dual hinge opening stop — 110° engineering fit prototype

![Rear hinge stop mechanism](assets/renders/sony-fw50-hinge-stop.jpg)

Two integral stop pairs limit nominal lid travel at 110 degrees without extra hardware. Revised full shell and retainer-compatible lid plus two small one-hinge coupons are exported. Basic mesh tests and 25 sampled geometry assertions passed, including deliberate overtravel obstruction. The rear envelope increases by 5 mm. Actual strength, pin fit, angle, tipping stability and physical retention remain untested. [Print/test guide and STL links](prototypes/sony-hinge-stop-test.md) · [CAD](cad/sony-hinge-stop/hinge-stop.scad). Compact front latch integration and full physical validation remain pending.


## Sony A6000 NP-FW50 v1.0 — complete engineering print prototype

![Sony v1.0 assembled](assets/renders/sony-v1-open.jpg)

![Sony v1.0 exploded](assets/renders/sony-v1-exploded.jpg)

The integrated 3U model includes the manual captive latch, 110° stops, separate dovetail plate, bayonet keeper, two NP-FW50 inserts, four SD slots, and removable lid retainer with TPU pads. **[Download the complete STL print ZIP](exports/sony-v1/sony-np-fw50-v1-print-package.zip)** (21 STL files: 12 unique main models / 16 main printed pieces, plus 9 test/dummy models). [Print and assembly guide](prototypes/sony-v1-print-guide.md) · [Print manifest](exports/sony-v1/print-manifest.csv) · [Full CAD master](cad/sony-v1/sony-v1.scad). All packaged meshes passed basic mesh checks, and 33 sampled integration assertions passed. ZIP verified. This is ready for slicer preparation and prototype printing, not production qualification or machine-ready G-code. Actual filament profile, hardware, physical fit/strength, and transport retention remain unverified; start with gauge and coupons. Prior prototypes are retained as history.
