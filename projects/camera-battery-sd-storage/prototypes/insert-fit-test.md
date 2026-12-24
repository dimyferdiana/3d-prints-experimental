# Insert interface — fit test v0.1

The enclosure design is deliberately independent of the Sony battery model: a dark matte outer shell, recessed latch candidate, rounded silhouette, replaceable drop-in inserts, and a common locating interface. Final box dimensions, hinge/latch, insert footprint and battery slots remain pending.

![Minimalist rugged V1 concept and fit coupon](../assets/minimalist-rugged-v1.svg)

## Experiment

A **straight-sided rectangular locating tongue** is the first fit experiment. It locates an insert horizontally; it does not lock it vertically. For the final product, lid retention or another positive retention mechanism must be designed and tested separately. The coupon is not a battery holder or a final mounting standard.

| Part | Size (mm) | Notes |
| --- | --- | --- |
| Coupon plate | 64 × 34 × 6 | 3 blind pockets, 3.3 mm deep |
| Key | 16 × 24 × 7 | 12 × 20 × 3 tongue; 16 × 24 × 4 grip |
| 1 dot | 12.4 × 20.4 | 0.20 mm XY clearance per side |
| 2 dots | 12.6 × 20.6 | 0.30 mm XY clearance per side |
| 3 dots | 12.8 × 20.8 | 0.40 mm XY clearance per side |

The depth difference of 0.3 mm is a starting assumption. This test does not validate Z fit under a closed lid or a loaded tray.

## Files

- [Parametric source](../cad/insert-fit-coupon.scad)
- [Coupon STL](../exports/insert-fit-coupon.stl)
- [Key STL](../exports/insert-fit-key.stl)

## Print and test on Creality K2 SE

1. Import both STLs into a compatible slicer. Keep the coupon flat, pockets facing up; print the key with its wide flange flat on the bed, tongue facing up. No supports are intended.
2. Select your calibrated printer and filament profile. As a starting point if using a 0.4 mm nozzle, try 0.2 mm layer height, 3 wall loops and 15–20% infill; review top/bottom layers and sliced geometry. Keep the same settings as future inserts.
3. Check preview, print both parts, allow to cool, remove any loose stringing without changing the test geometry.
4. Invert the key and try 3 dots (0.40) first, then 2 dots (0.30), then 1 dot (0.20). Do not force a tight fit.
5. For each, record whether it drops in freely, can be extracted by hand, and has excessive lateral movement. Repeat three times. Select the smallest reliably removable clearance with acceptable movement.
6. Re-test in final material, orientation and geometry before committing to enclosure dimensions. Scale and larger contact surfaces may affect fit.

| Clearance per side (mm) | Insertion / extraction | Side play | Pass / fail | Notes |
| --- | --- | --- | --- | --- |
| 0.40 | | | | |
| 0.30 | | | | |
| 0.20 | | | | |

Record filament, nozzle, layer height, flow calibration, measured key/pocket sizes and printer settings with results.

## Digital validation

Generated with OpenSCAD 2021.01. Both binary STL exports passed a basic closed-edge manifold check and positive signed volume check, with bounding dimensions matching their design. Physical printing, slicer validation and actual fit are still pending.

## Next decision

After fit results, use the chosen clearance as a candidate parameter in the modular interface. Battery model and dimensions remain needed before final enclosure footprint and storage insert geometry can be defined.
