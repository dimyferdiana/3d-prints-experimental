# Sony NP-FW50 captive flex latch v0.4 — print-test coupon

![Manual opening principle](../assets/flex-v04-operation.svg)

This revision replaces the obstructed v0.3 beam with a defined hook above the lid ledge, a fixed two-screw root, and a finger lip. It deliberately requires a pull to close as well as to open; there is no promised automatic snap action. No loose locking pin. Existing hinged shell and lid fixture reused; not yet integrated into full Sony case.

## Parts and assembly
- [Revised v0.4 beam STL](../exports/sony-latch/flex-v04-beam.stl), one.
- [Hinged shell coupon](../exports/sony-latch/hinged-shell.stl), one.
- [Hinged lid coupon](../exports/sony-latch/hinged-lid.stl), one.
- [Parametric CAD](../cad/sony-latch/flex-v04.scad); [check script](../cad/sony-latch/validate-flex-v04.py).
- Trial hardware: two M3 through screws with washers and nuts for the beam root; nominal combined coupon and root thickness 12 mm, so M3 x 18 mm is a starting candidate (confirm nut, washer, protrusion and screw fit before use). A retained M3-compatible pin/bolt for the 30 mm hinge span; choose length to accommodate end washers/nut and leave rotation free. No glue.

Beam dimensions 14 x 35.5 x 5 mm printed; printable outer face at Z=0. Working leaf 28 mm long, 1.6 mm thick, 8 mm wide. Two 3.4 mm holes, 8 mm center spacing. Nominal hook underside 0.5 mm above the closed ledge and 1 mm overlap in the outward/inward direction. Root sits on front raised land, with the lip above lid ledge. Pull outward, raise lid, release when clear; to close, pull and hold while lowering lid, then release. Do not force the lever.

## Digital check
- New STL: 452 triangles, all undirected mesh edges occur twice, positive signed volume ~839.8 mm³, Z minimum 0.
- Resting hook versus lid: no intersection at 0°, interference at -2° (intended obstruction to opening with lever unpulled).
- With assumed 3.5 mm tip pull: empty beam/lid intersection in all 17 samples (0, -0.5, -1, -1.5, -2, -2.5, -3, -4, -5, -6, -8, -10, -15, -20, -45, -70, -100 degrees).
- Beam vs shell: coplanar root mating surface gave non-manifold warnings at rest and pulled. No volumetric clearance claim is made for this check; root nominally meets land at y=-3.
- Approximation uses cantilever tip-load displacement distribution; estimated nominal small-deflection surface strain at the root is 3*t*delta/(2*L²) ~1.07% for t=1.6, delta=3.5, L=28 mm. This excludes stress concentration at the root step, print anisotropy, large-deflection effects and actual strength. The CAD sweeps an assumed curved shape, not simulated elastic response. No validated force or fatigue life.
- Not a continuous sweep, no fastener models, no material or physical validation. Existing hinge fixture has a closed shell/lid contact warning documented separately.

## K2 SE test
Print beam first in PETG as an experiment, with outer face flat and check slicer preview: 0.4 mm nozzle, 0.2 mm layer, sufficient wall loops to fill 1.6 mm leaf, avoid supports on critical hook face where possible. Inspect layer bonding, hole fit and root step; do not force a stiff or cracked beam. Print shell and lid coupons if not already available, orient/reposition in slicer (original fixture retains assembly coordinates). Check fastener heads, washers, nut access and any interference. With dummy contents only: measure actual outward travel and effort, verify resting hook capture, open/close slowly, inspect deformation and repeat modest cycles only while undamaged. Record permanent set/cracks and any accidental release. If latch does not recover or close freely, revise thickness, root radius or hook dimensions before integration. Full case latch mounting, lid retainer, hinge opening stop and transport protection remain pending.

Earlier coupons remain as design history. This is the preferred next print test, not a production-ready latch.
