// Sony NP-FW50 3U v1.0 engineering prototype (mm).
// 2 batteries + 4 SD, manual pull captive latch, 110 degree dual stops,
// removable padding, bayonet retained dovetail. Fit testing required.
use <../sony-fw50/sony-fw50-master.scad>
use <../sony-retainer/retainer.scad>
use <../sony-hinge-stop/hinge-stop.scad>
use <../sony-latch/flex-v04.scad>
use <../tool-free/bayonet-keeper.scad>
part="assembly"; // [assembly,shell,lid]
angle=-110;pull=0;
$fn=48;e=.02;
module final_shell(){
 difference(){stopped_shell();
 // shell wall plus 3 mm front land; two through holes for M3 latch root.
 for(x=[39,47])translate([x,-3-e,23.5])rotate([-90,0,0])cylinder(d=3.4,h=5.5+2*e);
 }
}
module final_lid(){union(){stopped_lid();translate([38,-5,46.5])cube([10,2.02,3]);}}
module mounted_latch(d=0){translate([28,0,15.5])flex(d);}
module final_top(a){rotate_top(a)children();}
module final_contents(){contents();for(x=[10,76]){
 translate([x,77.5,1.4])rotate([0,0,90])turn_key();
 translate([x,77.5,12.25])scale([1,1,2.6/3])split_washer();
 }}
// Nominal screw dimensions: 16 mm from external washer at y=-8.5
// to tip y=7.5, nut/washer inside at y2.5..5.4. Not actual hardware model.
module latch_hardware_inside(){
 for(x=[39,47]){
  translate([x,2.5,23.5])rotate([-90,0,0])cylinder(d=7,h=.5);
  translate([x,3,23.5])rotate([-90,0,0])cylinder(d=6.4,h=2.4,$fn=6);
  translate([x,5.4,23.5])rotate([-90,0,0])cylinder(d=3,h=2.1);
 }
}
module assembly(){
 color("#303638")final_shell();
 color("#89969e")contents();
 color("#70847d")for(x=[10,76]){translate([x,77.5,1.4])rotate([0,0,90])turn_key();translate([x,77.5,12.25])scale([1,1,2.6/3])split_washer();}
 color("#d2a059")mounted_latch(pull);
 color("silver")latch_hardware_inside();
 final_top(angle){color("#303638")final_lid();color("#9aaab4")plate();color("#d2a059")for(i=[0:2])world_pad(i);}
}
if(part=="shell")final_shell();
else if(part=="lid")translate([0,95.5,49.5])rotate([180,0,0])final_lid();
else if(part=="assembly")assembly();
