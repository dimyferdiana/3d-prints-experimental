// Experimental rotating side-entry hook latch coupon, mm.
// This is NOT an over-center latch; no retaining detent or final mounting.
// Shell and lid coupons are separate. The peg is integral to lid coupon.
part="lever"; // [lever,shell,lid]
$fn=64;
e=0.02;
module lever(){
 difference(){
  linear_extrude(height=3) hull(){circle(r=5);translate([0,18])circle(r=5);}
  translate([0,0,-e])cylinder(d=3.4,h=3+2*e);
  // Lateral entry channel for lid peg, open to right edge.
  translate([0,18,-e])cylinder(d=4.6,h=3+2*e);
  translate([0,15.7,-e])cube([7,4.6,3+2*e]);
 }
}
module shell(){
 difference(){
  union(){cube([30,4,30]);translate([3,-3,3])cube([24,3.02,24]);}
  translate([15,-3.1,15])rotate([-90,0,0])cylinder(d=3.4,h=7.2);
 }
}
module lid(){
 union(){
  cube([30,4,11.5]);
  translate([3,-3,3])cube([24,3.02,5.5]);
  // Peg extends outward; top of peg has no retainer yet.
  translate([15,-3,5])rotate([90,0,0])cylinder(d=4,h=5);
 }
}
if(part=="lever")lever();
if(part=="shell")shell();
if(part=="lid")lid();
