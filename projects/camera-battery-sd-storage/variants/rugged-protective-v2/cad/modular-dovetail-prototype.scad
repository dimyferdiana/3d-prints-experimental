// Rugged Protective V2 / 3U independent slide-fit experiment.
// Prototype only. All dimensions in mm. No battery dimensions assumed.
part = "assembly"; // [assembly,carrier,baseplate,keeper,module1,module2]
clearance = 0.30;   // Per side XY; test 0.20/0.30/0.40
pitch = 24;
rail_bottom = 5;
rail_top = 9;
rail_h = 2.4;
rail_len = 6;
z_slack = 0.30;
eps = 0.02;
$fn = 32;

module prism_y(profile, length) {
    translate([0,length,0]) rotate([90,0,0])
        linear_extrude(height=length) polygon(profile);
}
module male_rail() {
    prism_y([[-rail_bottom/2,-eps],[rail_bottom/2,-eps],
             [rail_top/2,rail_h],[-rail_top/2,rail_h]],rail_len);
}
module female_track(c) {
    // Female throat open at bottom. Pocket has drop-in relief at the front.
    translate([0,-eps,0]) prism_y(
        [[-rail_bottom/2-c,-eps],[rail_bottom/2+c,-eps],
         [rail_top/2+c,rail_h],[rail_top/2+c,rail_h+z_slack],[-rail_top/2-c,rail_h+z_slack],[-rail_top/2-c,rail_h]],20+2*eps);
    translate([-rail_top/2-c-0.01,-0.06,-0.06])
        cube([rail_top+2*c+0.02,9.1+eps,rail_h+z_slack+eps+0.05]);
}
module carrier() {
    // 86 x 52 mm test carrier; this is not the final case.
    difference() {
        union() {
            cube([86,52,2.5]);
            // Sidewalls and front/rear wall.
            translate([0,0,2.5]) cube([2.5,52,9.5]);
            translate([83.5,0,2.5]) cube([2.5,52,9.5]);
            translate([0,0,2.5]) cube([86,2.5,9.5]);
            translate([0,49.5,2.5]) cube([86,2.5,9.5]);
            // Front lip: plate slides approximately 1.8 mm forward under lip.
            translate([7,2.5-eps,5.75]) cube([72,4,2]);
            translate([7,2.5-eps,2.5-eps]) cube([72,2.5,3+eps]);
            // Left/right locating guides with nominal .30 mm clearance.
            translate([4.7,10,2.5-eps]) cube([2,26,3+eps]);
            translate([79.3,10,2.5-eps]) cube([2,26,3+eps]);
            // Rear bosses and captive nuts.
            for(x=[10,76]) translate([x,46,2.5-eps]) cylinder(h=3.25+eps,d=8);
        }
        for(x=[10,76]) {
            translate([x,46,-eps]) cylinder(h=6,d=3.4);
            // Hex pocket opening from underside; M3 nut, nominal 5.5 AF.
            translate([x,46,-eps]) cylinder(h=2.75+eps,d=6.75,$fn=6);
        }
    }
}
module baseplate() {
    union() {
        cube([72,35,3]);
        for(i=[0:2]) translate([12+i*pitch,15,3]) male_rail();
    }
}
module keeper() {
    // Shared rear bar: spans the plate tail and blocks insert release travel.
    // Two M3 fasteners into captive nuts in carrier.
    difference() {
        union() {
            cube([76,21,6.5]);
            // Rear stop catches the plate tail with 0.30 mm clearance.
            translate([2,11.8,-3]) cube([72,1.4,3+eps]);
        }
        for(x=[5,71]) translate([x,17.5,-eps]) cylinder(h=6.5+2*eps,d=3.4);
    }
}
module insert(n=1,c=clearance) {
    w=n*pitch-2;
    difference() {
        cube([w,20,10]);
        // Dummy compartment; floor above the dovetail is 4.5 mm thick.
        translate([2,2,4.5]) cube([w-4,16,5.5+eps]);
        for(i=[0:n-1]) translate([11+i*pitch,0,0]) female_track(c);
    }
}
module assembly() {
    color("#303638") carrier();
    color("#677879") translate([7,5,2.5]) baseplate();
    color("#9AAEB9") translate([8,8,5.5]) insert(1);
    color("#A8B9A5") translate([32,8,5.5]) insert(2);
    color("#C49652") translate([5,28.5,5.75]) keeper();
}
if(part=="carrier") carrier();
else if(part=="baseplate") baseplate();
else if(part=="keeper") translate([0,21,6.5]) rotate([180,0,0]) keeper();
else if(part=="module1") insert(1);
else if(part=="module2") insert(2);
else if(part=="assembly") assembly();
else assert(false,"Unknown part");
