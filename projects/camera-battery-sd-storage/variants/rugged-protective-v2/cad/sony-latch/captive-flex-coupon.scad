// Experimental integral cantilever latch. mm. No physical validation.
part="beam"; // [beam,shell,lid]
$fn=48; e=0.02;
module shell(){difference(){union(){cube([30,4,30]);translate([3,-3,3])cube([24,3.02,24]);} for(x=[11,19]) translate([x,-3.1,8])rotate([-90,0,0])cylinder(d=3.4,h=7.2);}}
module lid(){union(){cube([30,4,11.5]);translate([3,-3,3])cube([24,3.02,5.5]); // retaining ledge: lip protrudes outward
 translate([10,-5,3])cube([10,2.02,3]);}}
// Flat for printing: X across latch, Y is case vertical, Z is depth.
// Root at low Y. Hook projects towards lid; beam bends away from case.
module beam(){difference(){union(){
 cube([14,8,3]);
 translate([3,7.98,0])cube([8,22.02,1.6]);
 translate([3,27,1.58])cube([8,3,3]);
 translate([2,29,0])cube([10,4,2.2]);
 }for(x=[3,11])translate([x,3,-e])cylinder(d=3.4,h=3+2*e);}}
if(part=="shell")shell();else if(part=="lid")lid();else if(part=="beam")beam();
