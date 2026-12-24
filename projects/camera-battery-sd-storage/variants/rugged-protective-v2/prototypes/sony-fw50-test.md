# Sony A6000 / NP-FW50 — modular hybrid case v0.1

**Status: dimensioned CAD fit prototype, not a transport-ready case.** The chosen initial capacity is 2 NP-FW50 batteries + 4 full-size SD cards (3U). The user specified camera/battery but not capacity. The master also accepts 4–6 grid units; for example 5U gives 4 batteries + 4 SD cards. Only the 3U configuration is exported and checked here.

## Reference dimensions

| Item | Nominal dimensions | Source |
|---|---|---|
| Sony A6000 (ILCE-6000) battery | NP-FW50 | [Sony A6000 specification](https://www.sony.com/electronics/support/e-mount-body/ilce-6000/specifications) |
| Sony NP-FW50 | 31.8 × 18.5 × 45.0 mm W/H/D (approx.) | [Sony ACC-HDFW instructions 4-282-649-11(1)](https://pro.sony/s3/cms-static-content/operation-manual/4282649111.pdf) |
| Full-size SD | 32 × 24 × 2.1 mm | [SD Association](https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/) |

These are nominal reference envelopes, not a detailed drawing of the battery housing or contacts. Measure your particular genuine/third-party battery with caliper (including protrusions and contact geometry) before declaring fit. Measure actual cards too.

## Layout

![Open 3U prototype render, one battery and one card lifted to show removal](../assets/renders/sony-fw50-hybrid-prototype.jpg)

- Battery 1U: fits battery on the 18.5 × 45 mm side (31.8 mm vertical) to reduce case height. Individual nonconductive pocket, semicircular finger access along sidewalls; contacts should remain covered by the closed ends, subject to verification against real battery. No electrical contacts, charging or conductive fasteners inside the pockets.
- Battery pocket 19.3 × 45.8 mm, nominal +0.4 mm per side in X/Y. 23.5 mm usable pocket depth above 4.5 mm module floor. Battery projects 8.3 mm above rim on nominal geometry.
- SD 1U: 4 vertical slots, each 2.8 × 24.8 mm, depth 23.5 mm, nominal 0.35 mm per thickness side and 0.4 mm per width side. 32 mm card length vertical; 8.5 mm projects above rim.
- Each module is 22 × 50 × 28 mm; 24 mm pitch, 2 short dovetails per module (front and rear) with local drop-in relief. Slide 10 mm forward to engage. Existing 20 mm deep test modules do not fit this longer footprint; the **interface profile and clearance are reused, not the old baseplate**.
- Baseplate 72 × 65 × 5.4 mm. Rear keeper 76 × 25.7 × 9.5 mm, updated bayonet carrier. Two removable T-keys and flexible washers from previous iteration are reused.
- Shell core 86 × 87 × 44 mm, lid cap 5.5 mm, provisional ribs and hinge barrels. Combined closed envelope approximately 89.2 × 98 × 49.5 mm before any pin ends/added latch; larger than the shell core. Nominal center lid cavity roof Z47 vs device tops Z41.8/42.0; remaining space for a separately designed removable insulating retainer, not yet integrated.
- Two sets of 3 interleaving hinge knuckles integrated into shell/lid with replaceable M3 pin. This compact draft does not use the separate leaf coupon mounts. No opening limit stop yet.
- **External closure is not functional yet:** front shell/lid have solid reserved latch mounting lands. Previous rotary/over-center prototypes are not directly compatible with this height; design compact latch after fit/closure hardware tests. Do not use this incomplete case for transport.

## Files and quantity for fit prototype

| Part | Qty | Link |
|---|---:|---|
| Battery fit gauge (shallow, no rail; start here) | 1 | [fw50-fit-gauge.stl](../exports/sony-fw50/fw50-fit-gauge.stl) |
| Battery nominal dummy (no contacts) | 2 optional | [fw50-battery-dummy.stl](../exports/sony-fw50/fw50-battery-dummy.stl) |
| SD nominal dummy | 4 optional | [fw50-sd-dummy.stl](../exports/sony-fw50/fw50-sd-dummy.stl) |
| Battery tray | 2 | [fw50-battery.stl](../exports/sony-fw50/fw50-battery.stl) |
| SD tray | 1 | [fw50-sd.stl](../exports/sony-fw50/fw50-sd.stl) |
| Universal shell (3U) | 1 | [fw50-shell.stl](../exports/sony-fw50/fw50-shell.stl) |
| Lid | 1 | [fw50-lid.stl](../exports/sony-fw50/fw50-lid.stl) |
| Baseplate | 1 | [fw50-baseplate.stl](../exports/sony-fw50/fw50-baseplate.stl) |
| Shared rear keeper | 1 | [fw50-keeper.stl](../exports/sony-fw50/fw50-keeper.stl) |
| Existing bayonet key | 2 | [bayonet-key.stl](../exports/tool-free/bayonet-key.stl) |
| Existing flexible split washer | 2 | [bayonet-washer.stl](../exports/tool-free/bayonet-washer.stl) |

Hardware: two M3 × 30 mm screws/retained equivalent pins for the 24 mm wide hinge sets. Verify head/nut/washer lengths, actual hole fit, and pin retention; do not overtighten or clamp hinge rotation. Optional protective pad and seal are not yet designed. Bayonet sockets open to underside in current shell; no waterproof claim.

[Master editable OpenSCAD source](../cad/sony-fw50/sony-fw50-master.scad) · [Geometry validation script](../cad/sony-fw50/validate.py) · [Render source](../assets/renders/render-sony-fw50.py).

## K2 SE print and fit plan

1. Print only the shallow gauge first (no rail, about 6.57 cm³ solid CAD volume; sliced consumption depends on infill). Confirm actual battery thickness/length, fit, corners, and contact end; try with dummy before actual item. Do not force a real battery, and do not use damaged/swollen batteries.
2. Measure and record clearances. Adjust battery_clear (per side), rail_clear and sd_throat in the master. If using 0.4 mm nozzle, starting review: 0.2 mm layers, 3 wall loops, 15–20% infill. Use calibrated filament profile; check wall count/slicer and support at overhangs and horizontal bores. PLA fit test, PETG candidate final; final material requires testing.
3. Print 2 battery modules and 1 SD module, check insertion/retrieval and terminal isolation with no conductive hardware touching devices. Use nominal dummy blocks for assembly. Test bayonet washer/lock on previous coupon before committing the full shell.
4. Print shell, lid, baseplate, keeper. Lid and keeper exported top-face down; shell has horizontal hinge bores and integrated overhangs, so support may be necessary. Preview in slicer before printing. Assemble baseplate under lip, insert individual modules via 10 mm slide, fit keeper and push-turn keys, insert hinge pins. Verify motion and lid fit with dummy contents only.
5. Adapt compact front closure/retainer and test it before carrying equipment. Check opening stop, retention, inversion, and gentle handling using dummy loads. Do not claim waterproof/impact protection.

## Digital validation

Nine STL exports passed basic closed-edge and positive-volume checks. The validation script samples sleeve/plate/insert/Lid/key intersections including seven lid rotation angles (0 to -110 degrees), inserted nominal dummy envelopes, and nominal key movements. Physical print, latch fit, continuous motion, support, material strength, actual battery geometry and transport retention remain pending. Refer to the script for exact sampled positions.
