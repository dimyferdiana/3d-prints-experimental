# Hinged flex latch — rigid contact check

Status: **not print-ready as a functional latch**. The hinged fixture's placed beam and moving lid were intersected in OpenSCAD without allowing any deformation. Run [check-flex-contact.py](../cad/sony-latch/check-flex-contact.py) (Python 3 and OpenSCAD) with [check-flex-contact.scad](../cad/sony-latch/check-flex-contact.scad).

| Lid angle | Result for undeformed beam versus lid |
|---|---|
| 0° | Intersection; OpenSCAD warns about a non-manifold result |
| -1°, -2°, -3°, -5° | Non-empty rigid intersections |
| -10°, -20°, -45°, -70°, -100° | Empty intersection |

Negative angle denotes opening; closing follows the opposite direction. The non-empty intersections establish a potential obstruction in the assumed geometry, but do not prove a real flexible part can pass the ledge, close, engage, or release. Bounding-box sizes printed by the script are not the necessary elastic deflection. The 0° result has a non-manifold warning and should not be used for a volume claim. The checks use discrete angles; intervening collisions or clearance are unknown. The hinge pin, mounting screws, real case and spring behavior are absent.

The lid ledge, hook and beam require redesign and a documented deflection / clearance check, followed by a coupon print with dummy loads. Beam material, print orientation, fasteners, retention and fatigue remain unverified. The previous three part exports are geometry prototypes only; do not use this latch to carry batteries.
