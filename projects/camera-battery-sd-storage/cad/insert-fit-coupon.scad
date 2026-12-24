// Modular storage: fit coupon, rev 0.1. Units: mm.
// This tests a straight-sided drop-in locating tongue, NOT a latch.
// The removable key is printed flange-down, then inverted for testing.
part = "coupon"; // [coupon,key]
tongue_w = 12;
tongue_l = 20;
tongue_h = 3;
clearances = [0.20, 0.30, 0.40]; // per side, XY
pocket_depth = 3.3;
plate_w = 64;
plate_l = 34;
plate_h = 6;
centers = [12, 32, 52];
pocket_y = 19;
eps = 0.05;
$fn = 32;

module coupon() {
    difference() {
        cube([plate_w, plate_l, plate_h]);
        for (i = [0:2]) {
            c = clearances[i];
            translate([centers[i]-(tongue_w+2*c)/2,
                       pocket_y-(tongue_l+2*c)/2,
                       plate_h-pocket_depth])
                cube([tongue_w+2*c, tongue_l+2*c, pocket_depth+eps]);
            // Small engraved dots identify pockets: 1=.20, 2=.30, 3=.40.
            for (j = [0:i])
                translate([centers[i]+(j-i/2)*2.2, 4, plate_h-0.6])
                    cylinder(h=0.6+eps, d=1.4);
        }
    }
}

module key() {
    // Flange is a handle; flat on print bed, tongue faces upward.
    union() {
        cube([16, 24, 4]);
        translate([(16-tongue_w)/2, (24-tongue_l)/2, 4-eps])
            cube([tongue_w, tongue_l, tongue_h+eps]);
    }
}
if (part == "coupon") coupon();
else if (part == "key") key();
else assert(false, "Unknown part");
