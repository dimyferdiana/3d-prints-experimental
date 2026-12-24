# Quick-release over-center draw latch — V2 fit experiment

This experiment develops the **tool-free actuation** variant of the earlier rotary hook. It uses a lever, a slotted draw link, a keeper and a closed stop. The assembled latch does not require adhesive or removing a safety screw to open; M3 pins/fasteners and captive or locking nuts are still used during assembly. Over-center retention depends on real preload and material compliance, and is not yet proven.

![Over-center working principle](../assets/quick-release-mechanism.svg)

## Print files

| Part | File | Nominal bounding dimensions (mm) |
|---|---|---|
| Body coupon with stop | [toggle-body.stl](../exports/quick-release/toggle-body.stl) | 38 × 40 × 8.5 |
| Catch coupon | [toggle-catch.stl](../exports/quick-release/toggle-catch.stl) | 26 × 24 × 11 |
| Lever | [toggle-lever.stl](../exports/quick-release/toggle-lever.stl) | 27.5 × 10 × 4 |
| Draw link with exit slot | [toggle-link.stl](../exports/quick-release/toggle-link.stl) | 50.8 × 10.4 × 4 |

[Parametric OpenSCAD model](../cad/quick-release/overcenter-latch.scad) · [mesh and sampled-motion check](../cad/quick-release/validate.py).

## Hardware and installation

- 3 M3 screws/pins, washers, locking nuts/retainers; select lengths after measuring actual stacks. Initial candidates: M3 × 12–16 for body pivot, M3 × 16–20 for lever-to-link joint, M3 × 20–25 for keeper. Mounting holes take separate fasteners or a removable test jig.
- Lever sits approximately 0.5 mm above body; draw link sits 3 mm above lever top. Use spacers/washers to establish the gaps. Ensure the body pivot head clears the draw link as it passes above it.
- Keeper head or retaining washer must overlap the 4 mm slot, with enough space beneath the head for link to swing/slide laterally. Make sure fasteners cannot loosen and pivot joints remain free.
- Mount coupons coplanar with pivot and keeper centerlines aligned. Start with adjustable center spacing near 32.5 mm (nominal coupon gap 5.3 mm); use a test jig with adjustable position and a small, controlled compliant pad or spring. Do not force a rigid fixture through dead center.
- CAD axes: body pivot center (24,20); lever pin 9 mm from pivot; draw-link nominal pivot-to-slot distance 40.8 mm; lever closed candidate 196°, dead center 180°. The stop constrains further closure; horizontal release slot leads diagonally away from keeper.

## Operation and test

1. With dummy parts only, rotate the lever toward the open position. Guide the slotted link around the keeper shank. Verify washers and screw heads clear the moving pieces.
2. Bring the lever toward the closed stop. Adjust keeper spacing gradually; it should go across dead center with modest spring/compliant resistance, not require force or crack plastic.
3. At closed angle the tensile line of action should bias the lever toward its stop. Check whether it stays closed under gentle hand loading. Without preload this mechanism may open accidentally.
4. Lift/rotate the lever past dead center; the link should slacken, then slide out of the keeper via the diagonal exit slot. No screw removal is intended during normal actuation.
5. Perform 30 repeated cycles; check fit, excessive play, stop wear, hardware migration, and unwanted opening. Evaluate whether an independent detent or clip is needed. Re-test in intended material before integrating.
6. Use no real batteries or SD cards in the test fixture. Final latch mounting, clamp force, gasket compression and transport retention remain unvalidated.

Start with the calibrated K2 SE filament profile; if using 0.4 mm nozzle, 0.2 mm layers, 3 wall loops and 15–20% infill are example prototype settings. Print parts flat and inspect slicer preview; test tolerance and actual hardware before tightening.

| Test | Pass criterion | Actual |
|---|---|---|
| Pivot and keeper hardware | Rotates without binding; fasteners retained | Pending |
| Dead-center transition | Smooth transition without force/cracks | Pending |
| Closed retention | Lever rests against stop under compliant tension | Pending |
| Quick release | Opens by hand, no tool or safety-screw removal | Pending |
| Repeat cycles ×30 | No visible damage affecting fit or retention | Pending |
| Gentle dummy handling | No accidental release | Pending |

## Digital validation (not certification)

Four STL exports passed basic closed-edge and positive-volume checks. Twenty-four sampled positive-volume overlap checks passed: 11 lever/body positions and 13 modeled keeper-shank / hook positions. The model allowed up to 0.25 mm keeper compliance at dead center and followed the diagonal slot to approximately 83.5% of its centerline length at 110°. This is a sampled nominal motion calculation, not proof of continuous collision-free motion, full exit, actual spring force, fatigue, hardware head clearance, or physical lock performance. The fixture's compliance and fit are untested.
