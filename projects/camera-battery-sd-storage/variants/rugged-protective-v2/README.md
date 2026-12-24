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
| Product styling | Detailed open, closed and exploded render | Pending |
| Hinge and outer latch | Separate replaceable prototypes | Pending |
| Parametric final outer shell | Ribbed shell, lid and optional padding | Awaiting dimensions and interface tests |
| Camera-specific inserts | Sony, SD, later other cameras | Awaiting measurements |

Design starting points for the final case: shell walls 2.5–3 mm, ribs 2–3 mm, replaceable hinge pin, mechanical flip latch, optional EVA padding and gasket (no waterproof claim). PETG candidate for production, PLA/PETG for fit tests. These are unvalidated assumptions.

## Files

- [Assembly guide](assets/assembly-guide.svg)
- [Editable OpenSCAD](cad/modular-dovetail-prototype.scad)
- [Physical test protocol and STL links](prototypes/fit-test.md)

The V1 fit coupon remains available in the parent project. This V2 prototype tests a different mechanism, so its own tolerance test is required.
