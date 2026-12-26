# Sony NP-FW50 3U — removable lid retainer v0.1

Status: CAD fit prototype; physical validation pending. This lid replaces the original Sony lid only. The shell, dovetail baseplate, two battery modules and SD module remain unchanged. Front latch and hinge opening stop are not integrated, so this case is not yet transport-ready.

![Assembled retainer with nominal dummy devices](../assets/renders/sony-fw50-retainer.jpg)

## Architecture
- Removable rigid plate, 72 x 60 x 1.6 mm, secured to four short integral bosses underneath the lid. Nominal M2 x 4 mm small self-tapping screws are candidates; 2.4 mm plate clearance holes, 1.6 mm blind pilot holes. Pilot depth 2.95 mm, outer roof residual 0.4 mm at the pilot end. Confirm actual screw thread, penetration and fit; use no longer screws without checking. Do not overtighten or drill through roof. Screw hardware is not included in the STL.
- Two individual TPU battery pads (16 x 30 mm contact faces) and one shared SD pad (20 x 20 mm contact face). Twin flexible T-tabs pushed through plate slots, with 0.6 mm flanges on top of plate. Insert pads into unmounted plate, inspect flange seating, then attach plate. Pull flanges gently through slots to replace; flange retention and assembly force remain untested.
- Nominal pad body thickness 2.5 mm, contact plane at Z42.1: 0.3 mm gap above nominal battery top and 0.1 mm above nominal SD top. This limits upward travel geometrically without an assumed compressive preload. Measure actual battery/card heights and print deviations; adjust pad_t instead of forcing the lid shut. If real cards vary in height, shared pad may need splitting. This is not a seal.

## Parts for 3U prototype
| Qty | STL | Proposed material |
|---:|---|---|
| 1 | [Revised lid](../exports/sony-retainer/lid.stl) | PETG |
| 1 | [Retainer plate](../exports/sony-retainer/plate.stl) | PETG |
| 2 | [Battery pad](../exports/sony-retainer/battery-pad.stl) | TPU |
| 1 | [SD pad](../exports/sony-retainer/sd-pad.stl) | TPU |

[Editable CAD](../cad/sony-retainer/retainer.scad), [validation script](../cad/sony-retainer/validate.py), [render source](../assets/renders/render-sony-retainer.py). Existing [Sony fit protocol](sony-fw50-test.md) and [latch coupon](sony-flex-v04-test.md) still apply.

## Print and test on K2 SE
1. Print one battery pad and the plate first, with pad contact face down, using a calibrated flexible filament profile. Examine the T-tab head overhangs in slicer; use support only as needed. Print plate flat. 0.4 mm nozzle and 0.2 mm layer are starting points subject to material/profile.
2. Try pad insertion/removal and flange retention without screws, examine tearing or permanent deformation. Verify plate flatness. Print revised lid only after these tests; original lid is a baseline, do not drill it. The revised lid orientation follows original export; check hinge bore supports.
3. Verify M2 thread engagement with actual hardware in a test hole/coupon before using the lid. Avoid roof penetration. Fit plate with pads; confirm no protruding screw head can contact contents.
4. Test with dummy loads: confirm lid closes without pressure, verify individual battery and card travel, and check repeated pad and plate removal. Measure actual battery and SD heights independently. Never force or compress a real battery. Adjust CAD/pad_t for fit, use insulating pads only. With the complete latch later installed, test inversion and gentle handling with dummies. Retainer strength, fatigue, screw holding power and TPU wear are unverified.

No waterproofing, transport/drop protection or production reliability is claimed.

## Digital checks
Four binary STL meshes passed basic closed-edge and positive signed-volume checks. 24 sampled geometric assertions passed: plate/pad and lid/retainer mating checks; revised lid/retainer versus shell and nominal contents at ten angles from 0° to -110°; two deliberate dummy lift tests (battery +0.5 mm and SD +0.3 mm) confirmed collision with the individual pad / shared pad, respectively. No positive-volume overlap was detected in clearance checks (threshold 0.001 mm³). These are static checks, not continuous motion, TPU/fastener/screw models, or retention force. Bayonet keys/washer and external latch hardware are omitted in the intersection test; the underlying baseplate and keeper are included. Render shows nominal dummy devices and mounting holes without real screws.
