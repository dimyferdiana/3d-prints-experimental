// V2: push-turn-release bayonet keeper working prototype (mm).
// This replaces the original carrier and keeper, uses existing 3U plate/inserts.
// Two printed T-keys and two flexible split spring washers; no glue/metal screws.
use <../modular-dovetail-prototype.scad>
part="assembly"; // [assembly,carrier,keeper,key,washer]
$fn=48;
e=.02;
key_x=[10,76];
key_y=46.8;
foot_w=7.4;foot_d=3.5;foot_h=1.8;
shaft_d=3.5;
slot_w=8;slot_d=4.2;
roof=2.65; recess_top=3.45;
pressed_top=2.4;locked_top=3.2;
shaft_len=11.65;
collar_h=1.5;
module socket(){
 // Throat X orientation; cross recess Y at underside of roof.
 translate([0,0,-e]) cylinder(d=8.8,h=roof+2*e);
 translate([-slot_w/2,-slot_d/2,roof-e]) cube([slot_w,slot_d,5.75-roof+2*e]);
 translate([-slot_d/2,-slot_w/2,roof-e]) cube([slot_d,slot_w,recess_top-roof+e]);
}
module bayonet_carrier(){
 difference(){
 union(){
  cube([86,52,2.5]);
  translate([0,0,2.5-e])cube([2.5,52,9.5+e]);
  translate([83.5,0,2.5-e])cube([2.5,52,9.5+e]);
  translate([0,0,2.5-e])cube([86,2.5,9.5+e]);
  translate([0,49.5,2.5-e])cube([86,2.5,9.5+e]);
  translate([7,2.5-e,5.75])cube([72,4,2]);
  translate([7,2.5-e,2.5-e])cube([72,2.5,3+e]);
  translate([4.7,10,2.5-e])cube([2,26,3+e]);
  translate([79.3,10,2.5-e])cube([2,26,3+e]);
  for(x=key_x)translate([x-5,key_y-4.8,2.5-e])cube([10,9.6,3.25+e]);
 }
 for(x=key_x)translate([x,key_y,0])socket();
 }
}
module bayonet_keeper(){
 difference(){
 union(){
  cube([76,21,6.5]);
  translate([2,11.8,-3])cube([72,1.4,3+e]);
 }
 for(x=[5,71])translate([x-slot_w/2,18.3-slot_d/2,-e])cube([slot_w,slot_d,6.5+2*e]);
 }
}
module turn_key(){
 union(){
  translate([-foot_w/2,-foot_d/2,0])cube([foot_w,foot_d,foot_h]);
  translate([0,0,foot_h-e])cylinder(d=shaft_d,h=shaft_len+e);
  translate([0,0,foot_h+shaft_len-collar_h])cylinder(d=5.2,h=collar_h+e);
  translate([-6,-3,foot_h+shaft_len-e])hull(){
   for(x=[1,11])for(y=[1,5])translate([x,y,0])cylinder(r=1,h=3.2+e);
  }
 }
}
module split_washer(){
 // Print in flexible filament; free height 3 mm. Compressibility unverified.
 difference(){
  cylinder(d=9.6,h=3);
  translate([0,0,-e])cylinder(d=5.6,h=3+2*e);
  translate([0,-1.65,-e])cube([6,3.3,3+2*e]);
 }
}
module world_keeper(){translate([5,28.5,5.75])bayonet_keeper();}
module world_key(x,a,top){translate([x,key_y,top-foot_h])rotate([0,0,a])turn_key();}
module assembly(){
 color("#303638")bayonet_carrier();
 color("#677879")translate([7,5,2.5])baseplate();
 color("#9AAEB9")translate([8,8,5.5])insert(1,.3);
 color("#A8B9A5")translate([32,8,5.5])insert(2,.3);
 color("#C49652")world_keeper();
 for(x=key_x){
  color("#B7C5BF")world_key(x,90,locked_top);
  color("#637D70")translate([x,key_y,12.25])scale([1,1,2.6/3])split_washer();
 }
}
if(part=="carrier")bayonet_carrier();
else if(part=="keeper")translate([0,21,6.5])rotate([180,0,0])bayonet_keeper();
else if(part=="key")translate([6,3,foot_h+shaft_len+3.2])rotate([180,0,0])turn_key();
else if(part=="washer")translate([4.8,4.8,0])split_washer();
else if(part=="assembly")assembly();
