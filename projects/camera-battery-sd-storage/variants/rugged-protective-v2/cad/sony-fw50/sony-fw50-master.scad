// Sony A6000 NP-FW50 modular case — integration draft v0.1 (mm).
// Sources: Sony ACC-HDFW 4-282-649-11(1); SDA full-size SD 32×24×2.1.
// 3U default = 2 batteries + 4 SD; 5U = 4 batteries + 4 SD.
// Shell/lid/plate/keeper are printable fit prototypes. External latch is
// NOT integrated yet; front mounting lands reserved for compact latch.
use <../modular-dovetail-prototype.scad>
use <../tool-free/bayonet-keeper.scad>
part="assembly"; // [assembly,shell,lid,baseplate,keeper,battery,sd,fit-gauge,battery-dummy,sd-dummy]
units=3; // [3:1:6]
battery_clear=.4;
rail_clear=.30;
sd_throat=2.8;
lid_angle=0; // 0 closed; -100 open
pitch=24;
W=14+units*pitch;
D=87;
H=44;
wall=2.5;
floor_h=2.5;
module_h=28;
module_depth=50;
module_w=22;
plate_w=units*pitch;
plate_depth=65;
key_y=77.5;
key_x=[10,W-10];
hinge_y=D+4.5;
hinge_z=H+.8;
hinge_x=[W*.25-12,W*.75-12];
batt_thick=18.5;batt_long=45;batt_width=31.8;
lip_depth=.9;
$fn=36;
e=.02;
assert(units>=3 && units<=6,"Choose 3–6 grid units");
module rr(w,d,r){translate([r,r])offset(r=r)square([w-2*r,d-2*r]);}
module rounded_box(w,d,h,r){linear_extrude(height=h)rr(w,d,r);}
module shell_wall(){
 difference(){
 rounded_box(W,D,H,3);
 translate([wall,wall,floor_h])rounded_box(W-2*wall,D-2*wall,H-floor_h+e,.7);
 }
}
module socket(){
 translate([0,0,-e])cylinder(d=8.8,h=2.65+2*e);
 translate([-4,-2.1,2.65-e])cube([8,4.2,5.75-2.65+2*e]);
 translate([-2.1,-4,2.65-e])cube([4.2,8,3.45-2.65+e]);
}
module rear_barrel(x,l){
 translate([x,hinge_y,hinge_z])rotate([0,90,0])cylinder(d=7,h=l);
}
module shell_hinge(){
 for(x=hinge_x)for(s=[0,16.5])difference(){
 hull(){
  rear_barrel(x+s,7.5);
  translate([x+s,D-1.2,H-5])cube([7.5,1.4,2.5]);
 }
 translate([x+s-e,hinge_y,hinge_z])rotate([0,90,0])cylinder(d=3.4,h=7.5+2*e);
 }
}
module lid_hinge(){
 for(x=hinge_x)difference(){
 hull(){
  rear_barrel(x+8,8);
  translate([x+8,D-1.2,H+1.8])cube([8,1.4,2.7]);
 }
 translate([x+8-e,hinge_y,hinge_z])rotate([0,90,0])cylinder(d=3.4,h=8+2*e);
 }
}
module shell(){
 difference(){
 union(){
  shell_wall();
  // Baseplate front retaining lip, stop and side guides.
  translate([7,2.5-e,5.75])cube([plate_w,4,2]);
  translate([7,2.5-e,2.5-e])cube([plate_w,2.5,3+e]);
  translate([4.7,10,2.5-e])cube([2,56,3+e]);
  translate([W-6.7,10,2.5-e])cube([2,56,3+e]);
  // Bayonet sockets stand behind the baseplate's removal envelope.
  for(x=key_x)translate([x-5,key_y-4.8,2.5-e])cube([10,9.6,3.25+e]);
  shell_hinge();
  // Rugged exterior ribs; protected corners, no internal protrusions.
  for(i=[0:units-1])for(y=[-1.6,D-e])
   translate([7+i*pitch+5,y,3])cube([3,1.6+e,H-7]);
  for(x=[-1.6,W-e])for(y=[18,43,68])
   translate([x,y,3])cube([1.6+e,3,H-7]);
  // Reserved face for shortened draw latch; no untested screw holes.
  translate([W/2-12,-3,17])cube([24,3+e,24]);
 }
 for(x=key_x)translate([x,key_y,0])socket();
 }
}
module lid(){
 union(){
  difference(){
   translate([0,0,H])rounded_box(W,D,5.5,3);
   translate([wall,wall,H-e])rounded_box(W-2*wall,D-2*wall,3.0+e,.7);
  }
  // Downward locating ring, no seal. 0.4 mm clearance to shell wall.
  difference(){
   translate([wall+.4,wall+.4,H-lip_depth])rounded_box(W-2*(wall+.4),D-2*(wall+.4),lip_depth+3.05,1);
   translate([wall+1.7,wall+1.7,H-lip_depth-e])rounded_box(W-2*(wall+1.7),D-2*(wall+1.7),lip_depth+3.05+3*e,.8);
  }
  lid_hinge();
  translate([W/2-12,-3,H])cube([24,3+e,5.5]);
 }
}
module moving_lid(a){
 translate([0,hinge_y,hinge_z])rotate([a,0,0])translate([0,-hinge_y,-hinge_z])lid();
}
module sony_plate(){
 union(){
  cube([plate_w,plate_depth,3]);
  for(i=[0:units-1])for(y=[15,40])translate([12+i*pitch,y,3])male_rail();
 }
}
module sony_keeper(){
 difference(){
 union(){
  cube([W-10,D-61.3,6.5]);
  // y=70.3..71.7 world position; tail block matches baseplate tail at y=70.
  translate([2,11.8,-3])cube([plate_w,1.4,3+e]);
 }
 for(x=[5,W-15])translate([x-4,key_y-58.5-2.1,-e])cube([8,4.2,6.5+2*e]);
 }
}
module tracks(){for(y=[0,25])translate([module_w/2,y,0])female_track(rail_clear);}
module battery(c=battery_clear,gauge=false){
 // Battery on its side: thickness X; long side Y; width Z.
 mh=gauge?12:module_h;
 difference(){
  cube([module_w,module_depth,mh]);
  translate([(module_w-batt_thick-2*c)/2,(module_depth-batt_long-2*c)/2,4.5])
   cube([batt_thick+2*c,batt_long+2*c,mh-4.5+e]);
  if(!gauge){
   translate([-e,module_depth/2,mh])rotate([0,90,0])cylinder(r=8,h=module_w+2*e);
   tracks();
  }
 }
}
module sd(){
 difference(){
  cube([module_w,module_depth,module_h]);
  for(i=[0:3])translate([4.4+i*4.4-sd_throat/2,(module_depth-24.8)/2,4.5])
   cube([sd_throat,24.8,module_h-4.5+e]);
  tracks();
 }
}
module dummy_battery(){cube([batt_thick,batt_long,batt_width]);}
module dummy_sd(){cube([2.1,24,32]);}
module world_plate(){translate([7,5,2.5])sony_plate();}
module world_keeper(){translate([5,58.5,5.75])sony_keeper();}
module world_batt(i,dy=0,c=battery_clear){translate([8+i*pitch,8+dy,5.5])battery(c);}
module world_sd(dy=0){translate([8+(units-1)*pitch,8+dy,5.5])sd();}
module world_key(x,a=90,top=3.2){translate([x,key_y,top-1.8])rotate([0,0,a])turn_key();}
module world_batt_dummy(i){translate([8+i*pitch+(module_w-batt_thick)/2,8+(module_depth-batt_long)/2,10])dummy_battery();}
module world_sd_dummy(i){translate([8+(units-1)*pitch+4.4*(i+1)-1.05,8+(module_depth-24)/2,10])dummy_sd();}
module assembly(){
 color("#303638")shell();color("#303638")moving_lid(lid_angle);
 color("#677879")world_plate();color("#C49652")world_keeper();
 for(i=[0:units-2]){
  color("#9AAEB9")world_batt(i);
  color("#4B5155")world_batt_dummy(i);
 }
 color("#A8B9A5")world_sd();
 for(i=[0:3])color("#24292D")world_sd_dummy(i);
 for(x=key_x){
  color("#BFCCA9")world_key(x);
  color("#637D70")translate([x,key_y,12.25])scale([1,1,2.6/3])split_washer();
 }
}
if(part=="shell")shell();
else if(part=="lid")translate([0,D+8.5,H+5.5])rotate([180,0,0])lid();
else if(part=="baseplate")sony_plate();
else if(part=="keeper")translate([0,D-61.3,6.5])rotate([180,0,0])sony_keeper();
else if(part=="battery")battery();
else if(part=="sd")sd();
else if(part=="fit-gauge")battery(battery_clear,true);
else if(part=="battery-dummy")dummy_battery();
else if(part=="sd-dummy")dummy_sd();
else if(part=="assembly")assembly();
