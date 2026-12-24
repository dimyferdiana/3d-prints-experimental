# Sony rotary hook with removable locking pin — coupon v0.2

**Experimental coupon, not a finished latch.** A second hole 8 mm from the pivot and a removable printed pin are intended to block lever rotation in the closed position. Pull the pin before rotating the hook. This changes the earlier over-center concept and requires an extra loose part.

Files: [lever](../exports/sony-latch/retained-lever.stl), [shell](../exports/sony-latch/retained-shell.stl), [lid](../exports/sony-latch/retained-lid.stl), [locking pin](../exports/sony-latch/retained-locking-pin.stl), [OpenSCAD](../cad/sony-latch/retained-hook-coupon.scad).

Nominal pin diameter 3 mm, holes 3.4 mm; actual pin retention is unknown and it may fall out. An M3 pivot fastener and appropriate retention hardware are needed but not fully specified. Peg 4 mm, hook slot 4.6 mm. Each coupon backing is 4 mm, not the real shell wall. The test pieces do not include a hinge or assembly fixture.

For nominal closed alignment, place the lid coupon bottom at shell coupon height 28 mm with front faces aligned; pivot and peg centers then have a separation of 18 mm. The lever plane needs to be placed on the front side at the peg, with suitable pivot spacing; exact spacers, axial clearances and peg capture are not validated. Print using dummy loads only, inspect slicer supports and hardware, and do not modify the full case based on assumed hole locations.

OpenSCAD generated four solids; no complete 3D collision sweep or physical test has been performed. The lever–peg path, access, closing/release, pin retention, fatigue and compatibility with the actual shell/lid and hinge remain open. The separate pin has no anti-loss or snap-retention feature. Do not use to transport equipment.
