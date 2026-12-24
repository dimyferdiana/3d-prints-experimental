// Sony 3U latch mounting coupon; millimetres. Not a functional closure.
part="shell"; // [shell,lid]
$fn=48;
module shell_coupon(){
 difference(){
  union(){cube([30,4,30]); translate([3,-3,3])cube([24,3.02,24]);}
  // Through-holes for M3 trial hardware. Coordinates are experimental.
  for(x=[9,21]) translate([x,-3.1,10]) rotate([-90,0,0]) cylinder(d=3.4,h=7.2);
 }
}
module lid_coupon(){
 difference(){
  union(){cube([30,4,11.5]);translate([3,-3,3])cube([24,3.02,5.5]);}
  for(x=[9,21]) translate([x,-3.1,5.75]) rotate([-90,0,0]) cylinder(d=3.4,h=7.2);
 }
}
if(part=="shell") shell_coupon();
if(part=="lid") lid_coupon();
