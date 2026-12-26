# Sony NP-FW50 3U — dual 110° hinge stop v0.1

**CAD fit prototype, not a load-rated hinge.** Adds two integral radial stops to both outer ends of the existing hinge groups. The retainer lid design, original M3 pin axis, baseplate, battery and SD modules remain in place. No additional screws, glue or loose stop parts. Front latch remains a separate coupon and is not integrated.

![Operation diagram](../assets/sony-hinge-stop-operation.svg)

![Rear view at 110 degrees](../assets/renders/sony-fw50-hinge-stop.jpg)

## Design
- Fixed shell stops and lid lugs are at x=4.5..9 and 77..81.5 mm. Both are 4.5 mm wide. The axis is y=91.5, z=44.8 mm.
- Radial sectors: fixed 191..375 degrees (375 == 15), lid 125..155 degrees. At -110 degrees the leading moving face nominally meets the fixed face. The fixed sector is trimmed to y>=84.5 mm to avoid the lid locating ring; moving sector is trimmed to z<=49.5 mm to preserve the lid's flat print face. Actual stop angle will vary with tolerances, flex, wear and pin play. No guarantee of self-support or resistance to tipping.
- Shell rear envelope increases by 5 mm; approximate closed overall envelope 89.2 x 103 x 49.5 mm before hinge pin ends or future latch. Internal layout and nominal clearances preserved.
- The first draft had interference at 0 and -1 degrees; the y-trim removes that interference in the revised CAD. Existing latch remains untested.

## Files
| Qty | STL | Purpose |
|---:|---|---|
| 1 | [Shell hinge coupon](../exports/sony-hinge-stop/shell-coupon.stl) | Exact left-side rear-wall/hinge/stop crop, 30.5 x 15.5 x 15.3 mm |
| 1 | [Lid hinge coupon](../exports/sony-hinge-stop/lid-coupon.stl) | Matching crop, 30.5 x 16 x 8.2 mm |
| 1 | [Revised full shell](../exports/sony-hinge-stop/shell.stl) | Two fixed stops |
| 1 | [Revised full lid](../exports/sony-hinge-stop/lid.stl) | Two moving lugs and retainer mounting bosses |

[Editable OpenSCAD](../cad/sony-hinge-stop/hinge-stop.scad) · [Validation script](../cad/sony-hinge-stop/validate.py) · [Render source](../assets/renders/render-sony-hinge-stop.py). Existing [retainer files](sony-retainer-test.md) are reused unchanged (plate and pads).

## Print and test
Print the small coupons first in PETG or the intended case filament. Existing 3.4 mm nominal bores accept experimental M3-compatible retained pins; verify hole fit with caliper and actual hardware. The coupon hinge span is 24 mm; an M3 x 30 mm bolt is a possible candidate with washers/nut (check thread clearance and length; captive retention required). Use slicer preview, particularly horizontal bores and stopper profiles; support may be needed. 0.4 mm nozzle, 0.2 mm layer, calibrated filament profile are starting values. The crop tests one side, not whole-case stiffness or dual-stop load sharing.

Check coupon (without contents): smooth closure, angle of first stop contact using protractor, repeat gentle opening/closing. Do not force past stop. Inspect layer separation, permanent deformation, pin fit and root attachment; evaluate on full case later using only dummy contents first. Stop geometry has not been stress-tested; loaded case stability, impact, fatigue and transport retention remain open. If lid weight or handling causes root cracking or uneven contact, redesign/reinforce before production. No waterproof or impact protection claim.

## Digital checks
All four STL meshes passed basic closed-edge and positive-volume checks. 25 sampled assertions passed: 13 full lid/shell clearance positions from 0 to -110 degrees (including -109.5 and -110), seven contents-clearance positions, three deliberate stop-overtravel intersections at -110.5, -111 and -115 degrees, and two separate checks confirming both stop pairs obstruct overtravel at -111 degrees. Values of positive intersection volume at -110.5, -111 and -115 were 0.81949, 1.65555 and 8.99613 mm³ respectively; the simulation does not permit actual interpenetration, so these are geometric obstruction evidence, not force calculations. No material, pin/fastener, latch, washer/key geometry or continuous-motion simulation; nominal contents include baseplate, keeper, inserts and dummy devices. Actual fit and physical strength remain unverified.
