# V2 hinge and rotary hook — mechanical experiments

Two independent test coupons allow lid hardware to be tested before the actual case dimensions are known. Neither is an enclosure or a validated transport lock. No glue is needed.

## Hinge: two leaves with replaceable pin

![Hinge and rotary hook working principles](../assets/closure-mechanisms.svg)

Print [hinge-body.stl](../exports/closures/hinge-body.stl) and [hinge-lid.stl](../exports/closures/hinge-lid.stl) once each. The 24 mm hinge has 3 interleaving knuckles, 0.5 mm nominal axial gaps, 3.4 mm bore, and 3 mm leaf thickness. Place leaves flat with knuckles interleaved and insert an M3 × 30 mm screw or equivalent 3 mm pin. Use washers and a locking nut/retainer so the pin cannot migrate; leave the assembly free to rotate. Use the 3.4 mm mounting holes to attach test leaves to scrap material if desired. Mounting holes are not the hinge pin.

OpenSCAD reference angle: 0 degrees = leaves flat/open, 180 degrees = folded/closed. The final enclosure needs an opening stop, mounting reinforcement, and lid clearance tailored to the outer shell. Do not assume those are now validated.

## Rotary hook: replaceable pivot and keeper

Print [latch-body.stl](../exports/closures/latch-body.stl), [latch-lid.stl](../exports/closures/latch-lid.stl), and [latch-hook.stl](../exports/closures/latch-hook.stl). These are detached test pieces representing a sidewall and lid; they are not the final external mounting geometry.

- Two coupon blocks lie coplanar with 0.8 mm seam gap, pivot and keeper centered 28 mm apart. Use a jig/clamps to maintain alignment for motion tests.
- M3 pivot and keeper shanks, suitable washers/spacers, locknuts and removable M3 safety screw. Starting length M3 × 12–16 mm; verify the stacked height, nut and head clearance against hardware in hand.
- Set pivot clearance so the hook turns freely. The lever is 4 mm thick with a 3.8 mm arcuate exit slot for a nominal 3 mm keeper shank. The modeled 0.4 mm gap beneath the hook needs a spacer/washer or adjusted hardware.
- At the closed position the arc captures the keeper; the separate safety screw passes through the second matching hole in the body and prevents rotation. Make sure the keeper head or retaining washer overlaps the slot so the hook cannot lift off. Remove the safety screw, rotate the hook about 30 degrees counterclockwise, and disengage the lid coupon.
- The safety screw is deliberate for this experiment: it provides positive retention without an untested snap detent. It is not the tool-free quick release or over-center compression latch proposed for the final enclosure. A thumb screw or integrated detent requires a later test, and compression/sealing is not evaluated here.

## Print and test

For K2 SE, use your calibrated PLA/PETG profile; starting point with 0.4 mm nozzle: 0.2 mm layers, 3 wall loops, 15–20% infill. The hinge barrels include horizontal holes and local overhangs; inspect them in the slicer and add removable supports where necessary. Clear the bore carefully, then test the actual pin without force. Latch pieces print flat.

| Experiment | Pass criteria | Physical result |
|---|---|---|
| Hinge pin fit | Pin inserts without force; leaves rotate freely | Pending |
| Full hinge sweep | 0–180° sample positions without binding | Pending |
| Repeated hinge motion | 30 cycles; no visible cracking or pin migration | Pending |
| Hook sweep | Keeper shank moves out of arc when released | Pending |
| Safety screw | Engages matching hole; blocks unintended rotation | Pending |
| Locked hook | Gentle pull with dummy coupons does not release | Pending |
| Repeated hook motion | 30 cycles, no binding or visible wear affecting fit | Pending |

Use dummy loads only; do not use the coupons to secure camera gear. Record material, nozzle, actual pin diameter, hole fit, wear and any failure. Adapt the latch mechanism after this test.

## Source models

- [hinge-test.scad](../cad/closures/hinge-test.scad)
- [rotary-latch-test.scad](../cad/closures/rotary-latch-test.scad)
- [validate.py](../cad/closures/validate.py) checks closed-edge meshes, positive volume and sampled nominal kinematic overlap. Hardware heads, nuts, washers, printing tolerances and physical loads are not represented by the collision check.
