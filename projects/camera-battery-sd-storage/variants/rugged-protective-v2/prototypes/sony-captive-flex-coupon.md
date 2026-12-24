# Attached flex latch coupon — experimental v0.3

A proposed captive cantilever replaces the loose locking pin. The beam is screwed to a shell coupon; its projecting hook is intended to catch a ledge on a separate lid coupon. Pull the upper lip outward to clear the ledge. The latch stays attached during operation. This is a new snap/cantilever concept, not the previously discussed over-center mechanism.

Files: [beam](../exports/sony-latch/flex-beam.stl), [shell coupon](../exports/sony-latch/flex-shell.stl), [lid coupon](../exports/sony-latch/flex-lid.stl), [editable OpenSCAD](../cad/sony-latch/captive-flex-coupon.scad).

Approximate assembly to explore, not validated instructions: the coupons have no fixture or hinge. Align front faces and place the lid bottom at shell-coupon Z=28 mm; put the beam root against the raised shell face with its bottom at Z=5 mm, fixing through two 3.4 mm holes at X=11 and 19 mm / Z=8 mm. Beam is 1.6 mm thick along the flexing section; hole and hook clearance are preliminary. The beam projects toward the lid ledge in the closed position, intentionally requiring flex. Check path, lid rotation and hardware physically with dummies. Flat backing is 4 mm and does not reproduce the 2.5 mm shell wall. No fastener engagement, length, internal nut clearance, or actual case mounting is designed.

Export succeeded in OpenSCAD. There is no collision sweep, strain calculation, fatigue or physical print testing. Hook access and alignment remain unproven; lid cannot simply be assumed to snap shut. No retention-force, cycle-life, waterproof or impact claim. Print the small coupon and examine slicer orientation/support before any real battery is used. PETG is a candidate for experimentation, but flex life depends on filament, layer orientation and print settings. Do not transport equipment in the current prototype.

Next: build hinged coupon fixture, establish motion and flexible deflection, test printed beam and full hardware, then adapt shell/lid and add a retainer for the stored batteries and cards.
