# Sony NP-FW50 compact front latch — integration plan

Status: design proposal; no integrated latch CAD or printable latch exists yet.

## Goal
Close the Sony 3U lid with one hand using a mechanical latch; avoid adhesive. Preserve the interchangeable inserts and the separate bayonet keeper. The bayonet keeper retains inserts, not the case lid.

## Existing mounting geometry
At default 3U, W=86 mm. The existing front shell land is x=31..55, y=-3..0, z=17..41 mm; the lid land is x=31..55, y=-3..0, z=44..49.5 mm, in the closed CAD coordinate system. The 3 mm gap at z=41..44 belongs to the land geometry, not necessarily the closing travel. Other unit counts change W; center the latch parametrically.

## Proposed design
Adapt the earlier hinged over-center lever and draw link. Place the lower lever pivot on a shell bracket, the keeper on a separate lid bracket, both secured with M3 machine screws into captured nuts or threaded inserts. The printed bracket and keeper must not interfere with the lid's closing arc or expose fasteners inside battery pockets. Decide hole coordinates, mounting thickness, and clearances after CAD integration; do not drill the current solid lands from this plan alone. Add an accessible lever lip; consider a secondary safety feature if drop tests reveal accidental release.

## Development and validation
1. Measure available real case height and print accuracy using shell/lid coupon; retain current STL as baseline.
2. Make a front-wall/lid section coupon with the bracket, keeper, lever and replaceable M3 pins. Define pin retention and accessible nut geometry.
3. Model full opening/closing movement, lever/link motion and clearance with existing front ribs and lid; account for hardware heads and tool access.
4. Check mesh closure and sampled interferences, then fit-print coupon. Document material, tolerances, supports and orientation.
5. Test closing force, accidental opening, repeated use, drops and inversion using dummy contents; verify battery contact protection. Adapt before integrating into the full case.

No waterproof, impact-resistance, retention-force, or cycle-life claims. Lid padding/retainer and hinge opening stop remain separate pending work; do not carry batteries in the current incomplete case.
