# Sony A6000 NP-FW50 — Modular Rugged Case v1.0

**Engineering prototype — STL package for slicing and first physical print.** Capacity: 2 NP-FW50 batteries + 4 full-size SD cards. No adhesive. CAD checks do not establish production durability or transport safety. Actual device fit, spring behavior, pin/fastener fit, slicer orientation/support and retention require physical tests. Not a machine-ready G-code file.

[Open CAD render](../assets/renders/sony-v1-open.jpg) · [Exploded view](../assets/renders/sony-v1-exploded.jpg) · [Download complete STL ZIP](../exports/sony-v1/sony-np-fw50-v1-print-package.zip) · [Editable assembly master](../cad/sony-v1/sony-v1.scad) · [Print manifest](../exports/sony-v1/print-manifest.csv)

## Package
Unzip and read this guide. In the ZIP, 01_rigid and 02_flexible contain 12 unique main STL files (16 printed pieces total); 03_test_first contains optional test/dummy STLs. Folder 04_reference contains the render and mechanism illustrations. Each STL contains one part; duplicate using the specified quantity in the slicer.

| ZIP file (main) | Qty | Material candidate |
|---|---:|---|
| 01-shell.stl | 1 | PETG |
| 02-lid.stl | 1 | PETG |
| 03-baseplate.stl | 1 | PETG |
| 04-keeper.stl | 1 | PETG |
| 05-battery-insert.stl | 2 | PETG |
| 06-sd-insert.stl | 1 | PETG |
| 07-bayonet-key.stl | 2 | PETG |
| 08-latch.stl | 1 | PETG |
| 09-retainer-plate.stl | 1 | PETG |
| 10-bayonet-washer.stl | 2 | TPU |
| 11-battery-pad.stl | 2 | TPU |
| 12-sd-pad.stl | 1 | TPU |

Support-free printing is not guaranteed. Nozzle, filament and printer calibration not verified. Use separate slicer jobs for PETG and TPU. PLA can be used for early fit gauge/dummies, not an established final material.

### Hardware (not included in STL)
| Hardware | Qty | Fit candidate |
|---|---:|---|
| M3 retained hinge pin/bolt | 2 | M3 x 30 mm for 24 mm hinge span; check thread/shank and nut access |
| M3 latch fastening screw | 2 | M3 x 16 mm, low profile head |
| M3 washers and retained nuts | 4 washers + 2 nuts for latch, plus hinge end retention as needed | nominal washer thickness 0.5 mm; latch screw must not extend past y=7.5 mm inside shell |
| M2 small self-tapping screws | 4 | nominal 4 mm length, pilot 1.6 mm; confirm actual thread before mounting, do not drill through roof |

Use actual hardware dimensions to check clearance. For hinge use a freely turning pin or shank, not a tightly clamped screw through the knuckles. Fasteners must be retained and must not touch batteries or contacts. Screw heads / threads in render are illustrative. No metal hardware in battery pockets.

## K2 SE print order
Starting profile if using a 0.4 mm nozzle: PETG profile matched to filament, 0.2 mm layers, 3–4 perimeter loops, 15–25% infill for larger fit parts; inspect thin latch and retainer walls so they are solid across thickness. TPU requires its own calibrated profile. Avoid guessing hotend/bed temperatures: use filament and printer profiles. No model is sliced here, and time/weight depend on settings.

1. **First print battery-fit-gauge.stl**. Measure real NP-FW50, test nominal clearance with dummies before using batteries; check SD slot fit and terminal coverage. Print latch beam, latch fixture and hinge coupons before full case if possible. Optional bayonet carrier/keeper coupons test key/washer before a large print. The coupon hinge has a shorter span than actual storage case; use test to judge material, not as proof of full case performance.
2. PETG structural parts: shell upright, lid roof down (as exported), baseplate flat, keeper top-face down, inserts upright, key handle-face down, latch outer-face flat and retainer plate flat. Reposition on build plate as needed; shell/lid have horizontal hinge bores and undercuts, stopper and keeper may need support. Inspect all overhangs and remove supports without weakening features. Key head/foot and dovetails need slicer checks. Do not scale STLs globally to compensate fit; tune individual clearances in CAD.
3. TPU: washers free height 3 mm; key design assumes washer compresses to ~2.6 mm locked and further during release. Do not scale washer to 2.6 mm for print. Pad contact faces down, T-tab overhangs require preview and possibly supports. Print separately. Verify recovery, wear and secure seating.
4. After all small-part tests, print full shell/lid with same material profile, and remaining parts. Use dummy contents and stop if binding, cracks, interference, incomplete locking or excessive force.

## Assembly
1. Insert plate front edge under shell lip and seat fully. Drop individual inserts into local dovetail relief and slide each 10 mm forward to engage. Check both rails per module. Place shared rear keeper behind inserts.
2. Fit two TPU split washers on keeper and insert T-keys through keyed openings. Press/turn 90° then release; check key foot seats into cross recess and washer rebounds. Keeper must block insert removal and plate release. If keys become loose or washer does not recover, stop and revise; do not rely on this system until verified.
3. Fit two battery pads and one SD pad through retainer plate slots with flange on roof side. Mount plate to lid using four suitable M2 screws, not glue. Confirm screw tips do not penetrate outer roof. Pad positions must match contents. Nominal gaps: battery 0.3 mm, SD 0.1 mm; no assumed preload.
4. Attach lid with two retained M3 pins; verify stop at about 110° without forcing. Fix latch beam onto front shell land using two M3 screws through the drilled CAD holes with washer/nut on each side. No drilling needed in the model. Confirm actual screw end clearance (module front at y=8 mm); remove any protrusion that can contact inserts or devices.
5. Test closure with dummies: pull latch outward, lower lid, release; to open, pull and lift, then release when clear. No loose pin needed. Do not force shut; check overlap/engagement. Test gentle inversion with dummies only after secure closure; investigate looseness and cracking before real use. Battery terminals must be isolated from conductive parts.

## Envelope and scope
3U pitch 24 mm, nominal battery 31.8 x 18.5 x 45 mm, SD 32 x 24 x 2.1 mm. Closed shell/lid envelope ~89.2 x 105 x 49.5 mm (rear stops and lid ledge); including printed latch ~89.2 x 108 x 56 mm, excluding protruding hardware. Latch grip extends above lid; it is intended to be pulled manually in both directions of use. Actual opening angle, screw length, washer retention, TPU pad fit, tipping stability, and repeated use must be tested. Not waterproof or impact rated.

## CAD verification
33 sampled assembly assertions passed: resting hook blocks opening at -1°, pulled hook clear at 18 samples from closed through -110°, resting/deflected beam-shell checks, nominal internal latch hardware versus contents and shell, full top with retainer vs shell/contents/nominal internal hardware at eight angles, and deliberate hinge overtravel interference. Previous individual dovetail, bayonet, retainer and 110° stop checks are still relevant to their unchanged interfaces. All packaged STL files checked for twice-used mesh edges and positive signed volume. Geometry checks use nominal envelopes, approximated latch deflection and compressed washer height; they are not continuous sweeps, hardware head/real geometry checks, slicer checks, structural simulation, or transport safety tests. User's actual filament and printer are not available to physically verify.

Test references: [battery fit](sony-fw50-test.md), [bayonet](tool-free-keeper-test.md), [latch coupon](sony-flex-v04-test.md), [retainer](sony-retainer-test.md), [hinge stop](sony-hinge-stop-test.md).
