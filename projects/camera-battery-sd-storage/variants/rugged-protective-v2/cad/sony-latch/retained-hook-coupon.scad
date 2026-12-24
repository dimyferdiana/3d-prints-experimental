// Retained rotary hook coupon v0.2, not case-ready. Dimensions mm.
part="lever"; // [lever,shell,lid,locking-pin]
$fn=48; e=.02;
module lever(){
 difference(){
  linear_extrude(3) union(){hull(){circle(r=5);translate([0,18])circle(r=5);} hull(){circle(r=5);translate([8,0])circle(r=4);}}
  translate([0,0,-e])cylinder(d=3.4,h=3+2*e);
  translate([8,0,-e])cylinder(d=3.4,h=3+2*e);
  translate([0,18,-e])cylinder(d=4.6,h=3+2*e);
  translate([0,15.7,-e])cube([8,4.6,3+2*e]);
 }
}
module shell(){difference(){union(){cube([30,4,30]);translate([3,-3,3])cube([24,3.02,24]);}for(x=[15,23])translate([x,-3.1,15])rotate([-90,0,0])cylinder(d=3.4,h=7.2);}}
module lid(){union(){cube([30,4,11.5]);translate([3,-3,3])cube([24,3.02,5.5]);translate([15,-3,5])rotate([90,0,0])cylinder(d=4,h=5);}}
module locking_pin(){union(){cylinder(d=3,h=8);cylinder(d=7,h=2);}}
if(part=="lever")lever();else if(part=="shell")shell();else if(part=="lid")lid();else if(part=="locking-pin")locking_pin();
