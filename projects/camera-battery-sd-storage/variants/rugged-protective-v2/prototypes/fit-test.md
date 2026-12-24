# V2 removable baseplate and local dovetail — mechanical test

## Print these parts

| File | Quantity | Dimensions mm |
|---|---:|---|
| [carrier.stl](../exports/carrier.stl) | 1 | 86 × 52 × 12 |
| [baseplate.stl](../exports/baseplate.stl) | 1 | 72 × 35 × 5.4 |
| [keeper.stl](../exports/keeper.stl) | 1 | 76 × 21 × 9.5 |
| [module1-0.20.stl](../exports/module1-0.20.stl) | 1 | 22 × 20 × 10 |
| [module1-0.30.stl](../exports/module1-0.30.stl) | 1 | 22 × 20 × 10 |
| [module1-0.40.stl](../exports/module1-0.40.stl) | 1 | 22 × 20 × 10 |
| [module2.stl](../exports/module2.stl) | 1 | 46 × 20 × 10; 0.30 mm nominal clearance |

Hardware: two M3 × 12 mm machine screws and two standard M3 hex nuts (nominal 5.5 mm across flats). Check actual head, thread and nut dimensions before assembly. Screws are shared by all inserts; no adhesive or insert-level screw needed. A shared keeper must be in place for transport.

The dummy modules are not battery or SD card holders. All dimensions are provisional and used to test the mechanism only.

## Print orientation & setup

Print on the K2 SE using a calibrated material profile. Example starting settings for 0.4 mm nozzle: 0.2 mm layer height, 3 walls, 15–20% infill. Carrier, plate and dummy modules are exported upright; keeper is exported upside down so the rear stop grows upward (flip it for assembly). Inspect the short overhangs on the carrier lip and rail, grooves and nut pockets in your slicer. Supports may be needed depending on material and bridging performance; keep them out of mating surfaces where possible. Print the 0.40 module first, then 0.30 / 0.20 if needed; mark each on the outside before mixing them.

## Assembly

1. Remove debris; put two M3 hex nuts into the underside hex pockets of the carrier. Temporarily hold them during screw insertion if loose.
2. Drop the baseplate in with its front edge approximately 1.8 mm rearward of its final position. Slide toward the front until it sits under the retaining lip and reaches the front stop. Do not force it.
3. Start with the 0.40 mm 1U module. Place it 10 mm rearward of its final position; the wide entry relief should align with the rail.
4. Lower it to the plate, then slide 10 mm towards the front. Place the 2U example over the two adjacent rail positions in the same way.
5. Flip the rear keeper to its assembly orientation. Place it on the rear bosses; its downward stop sits behind the baseplate tail, with nominal 0.30 mm gap. Insert both screws into the underside nuts; hand-tighten without overtightening plastic.
6. Ensure module movement rearward is blocked (nominal 0.5 mm clearance). Try lifting both inserts gently. Do not transport valuable equipment before the result passes.
7. To remove one module, remove the shared keeper, slide only the chosen module 10 mm rearward, lift it out. Other modules can stay seated but are temporarily unlocked. To remove the plate, remove modules first, then slide plate rearward to clear the front lip and lift.

## Test matrix

| Test | Pass criteria | Actual |
|---|---|---|
| Baseplate installation | No force or binding; drops and slides to front stop | Pending |
| 0.40 mm 1U | Low insertion/removal force, acceptable side play | Pending |
| 0.30 mm 1U | Same | Pending |
| 0.20 mm 1U | Same; stop if binding | Pending |
| 2U spanning two rails | Both engage simultaneously | Pending |
| Keeper | Screws engage, bar seats, rear stop stays behind plate | Pending |
| Independent swap | 1U removed without moving 2U | Pending |
| Repeated cycles | 20 swaps, no visible cracking or wear that affects fit | Pending |
| Inversion | Dummy modules and baseplate remain seated, bar fastened | Pending |
| Gentle handling | No accidental release of locked dummy modules | Pending |

Use dummy inserts only; no real batteries for these tests. Record nozzle, filament, settings, measured clearance, fit and wear. Repeat in intended material before final case design.

## Digital checks

Seven binary STL files were generated in OpenSCAD 2021.01. All passed basic closed-edge and positive-volume checks. Twenty-one sampled solid-intersection checks passed (zero positive-volume overlap, contact faces permitted): 1U sliding at 0, 2.5, 5, 7.5, 10 mm for all three clearances; seated 2U; plate in entry and seated positions; keeper against plate, carrier and module. This is a sampled digital clearance check, not a continuous motion proof or physical validation. Slicer preview and real print/fit remain pending.
