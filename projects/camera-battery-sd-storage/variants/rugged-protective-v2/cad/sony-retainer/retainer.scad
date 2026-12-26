// Sony NP-FW50 3U lid retainer, fit prototype. All dimensions mm.
// Replaces lid only; baseplate and inserts remain unchanged.
// No adhesive; four small screws retain plate; TPU T-tabs retain pads.
use <../sony-fw50/sony-fw50-master.scad>
part="assembly"; // [assembly,lid,plate,battery-pad,sd-pad]
angle=0;
pad_t=2.5; // nominal 0.3 batt / 0.1 SD clearance, tune after measuring actual devices
$fn=40;e=.02;
plate_z=44.6;plate_t=1.6;
mounts=[[12,8.5],[74,8.5],[12,63],[74,63]];
function centers(i)=i==2?[67,33]:[19+24*i,33];
function offsets(i)=i==2?[-6,6]:[-10,10];
module rr(w,d,r){translate([r,r])offset(r=r)square([w-2*r,d-2*r]);}
module revised_lid(){
 difference(){
 union(){
 lid();
 for(p=mounts)translate([p[0],p[1],46.2])cylinder(d=5.8,h=.84);
 }
 // Blind nominal M2 pilots: leave 0.4 mm minimum outer roof intact.
 for(p=mounts)translate([p[0],p[1],46.15])cylinder(d=1.6,h=2.95);
 }
}
module plate(){
 difference(){
 translate([7,6,plate_z])linear_extrude(plate_t)rr(72,60,1.5);
 for(p=mounts)translate([p[0],p[1],plate_z-e])cylinder(d=2.4,h=plate_t+2*e);
 for(i=[0:2])for(y=offsets(i))let(c=centers(i))
 translate([c[0]-2.6,c[1]+y-4.1,plate_z-e])cube([5.2,8.2,plate_t+2*e]);
 }
}
module pad(sd=false,t=pad_t){
 // print contact face down; flexible twin mushroom tabs pass through plate.
 w=sd?20:16;d=sd?20:30;oy=sd?6:10;
 union(){
 translate([-w/2,-d/2,0])linear_extrude(t)rr(w,d,1);
 for(y=[-oy,oy]){
 translate([-2.45,y-3.95,t-e])cube([4.9,7.9,1.6+2*e]);
 translate([-3.65,y-5.15,t+1.6])cube([7.3,10.3,.6]);
 }
 }
}
module world_pad(i,t=pad_t){let(c=centers(i))translate([c[0],c[1],plate_z-t])pad(i==2,t);}
module retainer(){plate();for(i=[0:2])world_pad(i);}
module rot_lid(a){translate([0,91.5,44.8])rotate([a,0,0])translate([0,-91.5,-44.8])children();}
module contents(){for(i=[0:1]){world_batt(i);world_batt_dummy(i);}world_sd();for(i=[0:3])world_sd_dummy(i);world_plate();world_keeper();}
module assembly(){color("#303638")shell();color("#727d86")contents();rot_lid(angle){color("#303638")revised_lid();color("#8998a0")plate();color("#d2a059")for(i=[0:2])world_pad(i);}}
if(part=="lid")translate([0,95.5,49.5])rotate([180,0,0])revised_lid();
else if(part=="plate")translate([-7,-6,-plate_z])plate();
else if(part=="battery-pad")translate([8,15,0])pad(false);
else if(part=="sd-pad")translate([10,10,0])pad(true);
else if(part=="assembly")assembly();
