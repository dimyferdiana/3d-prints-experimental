# V2 tool-free baseplate locking bar — bayonet prototype

The original screw-fastened rear keeper remains an available fallback. This alternative replaces **only the 86 × 52 mm carrier and shared keeper**. It reuses the 72 × 35 mm baseplate, 1U modules and 2U module from the existing V2 dovetail test. No adhesive, metal screws or magnet required for this locking bar prototype. It does not change the lid latch/hinge.

![Push-turn bayonet principle](../assets/bayonet-assembly.svg)

![Prototype actual mesh visualization](../assets/renders/bayonet-keeper-prototype.jpg)

## Parts

| File | Qty | Size mm |
|---|---:|---|
| [bayonet-carrier.stl](../exports/tool-free/bayonet-carrier.stl) | 1 | 86 × 52 × 12 |
| [bayonet-keeper.stl](../exports/tool-free/bayonet-keeper.stl) | 1 | 76 × 21 × 9.5 |
| [bayonet-key.stl](../exports/tool-free/bayonet-key.stl) | 2 | 12 × 6 × 16.65 |
| [bayonet-washer.stl](../exports/tool-free/bayonet-washer.stl) | 2 | ~9.3 × 9.6 × 3 (flexible filament) |
| [Existing baseplate](../exports/baseplate.stl) | 1 | 72 × 35 × 5.4 |
| [Existing 1U 0.30](../exports/module1-0.30.stl) or [0.40](../exports/module1-0.40.stl) | 1 | 22 × 20 × 10 |
| [Existing 2U](../exports/module2.stl) | 1 | 46 × 20 × 10 |

[Parametric OpenSCAD](../cad/tool-free/bayonet-keeper.scad) · [Validation source](../cad/tool-free/validate.py) · [Blender mesh visualization source](../assets/renders/render-bayonet.py).

## Mechanism

The two T-feet enter the rectangular throats aligned in the X direction. When pressed, the heads sit in circular underside pockets where nominal rotation is free. Rotate bars parallel to Y (90 degrees) and release pressure, allowing the resilient washer to bias the feet upward into perpendicular keyed recesses. The recess blocks rotation and upward withdrawal, while the collars limit keeper lift. Never rely on friction alone. A broken, missing, or insufficiently springy washer may leave the key unseated and allow unintended rotation.

- T-foot: 7.4 × 3.5 × 1.8 mm; throat 8 × 4.2 mm.
- Shaft d3.5; collar d5.2; circular pocket d8.8.
- Nominal pressed foot top z2.4; locked z3.2. Nominal push stroke 0.8 mm.
- Nominal washer free height 3 mm, installed gap 2.6 mm locked / 1.8 mm pressed; this is a **fit experiment**. TPU may require softer geometry or a different compression spring/washer if force, creep or recovery is unsuitable.
- Socket is open underneath in the test carrier. Key handle projects above the carrier rim. Final shell must accommodate both, including lid clearance and any separate sealing design.
- The two keys are removable, not captive, so store them safely during swaps. A tether/captive alternative can be explored later.

## Print and assembly

1. Use calibrated Creality K2 SE PLA/PETG profile; candidate settings 0.2 mm layers, 3+ walls and 15–25% infill for coupon. Prioritize well-bonded key layers and test breakage; key shaft/foot stress is not evaluated.
2. Keeper and key are exported upside down for printing on their broad faces; check the small T-foot overhang and socket bridge. Add support if needed without obstructing mating faces. The carrier recess is open underneath. Inspect slicer and clear any debris. Reorient key with support if layer bonding or strength is poor; do not assume support-free.
3. Print split washers in suitable flexible material (such as TPU) using its calibrated profile. Fit around the key collar sideways, without tearing. Test compression from 3 mm to 2.6 and 1.8 mm outside the case: rebound and force must be acceptable. Do not substitute a stiff PLA washer.
4. Install the existing baseplate by sliding it under the front lip. Install individual dummy inserts by lowering and sliding 10 mm forward. Seat the new keeper over the plate's rear tail.
5. Align both T-keys longitudinally along X. Insert, press until foot is in circular pocket, turn 90 degrees, release. Knobs must align along Y and visibly return upward. Gently verify each cannot turn without pressing and cannot lift out.
6. To unlock, press the key, turn 90 degrees to the entry orientation and lift out. Repeat for other key; remove keeper. Slide/lift selected module only. Reinstall keeper and both keys before moving the box.
7. If the washer has inadequate rebound or the key is hard to insert/rotate, stop. Adjust geometry/correct clearance and repeat with dummy loads. The original [M3 keeper](fit-test.md) can also use suitable M3 thumb screws (check length/head and lid clearance) for a simpler hand-adjusted fallback.

## Physical test matrix

| Test | Acceptance | Result |
|---|---|---|
| Plate fit | Entry, seating and alignment same as previous 3U test | Pending |
| Key insertion | Both feet pass throat without force | Pending |
| Press / turn | Reaches 90 degrees without binding | Pending |
| Release/rebound | Foot seats in recess, both keys visibly lift | Pending |
| Reverse rotation | Cannot turn out without pressing | Pending |
| Pull | Key does not withdraw when cross-locked | Pending |
| Keeper lift | Collar and recess keep bar over rear plate; no accidental module release | Pending |
| Repeated operation | 30 cycles, no cracks or excessive play, washer rebounds | Pending |
| Gentle inverted dummy handling | No unintentional key release or module/plate movement | Pending |

Do not use the prototype for valuable electronics before physical validation. No rated pull force, durability, waterproof or impact claims.

## Digital validation

Four new STL solids passed closed-edge manifold and positive signed volume checks. 27 sampled nominal intersection checks passed, including entry, pressed rotation, rise into recess, expected interference against locked rotation and withdrawal, expected collar/keeper interference, compatibility with existing plate and insert, and a raised-keeper slide-blocking check. These are discrete CAD samples, not a continuous motion proof or physical test; the flexible washer's force/rebound, printing variance, load, wear, and final lid clearance remain unknown.
