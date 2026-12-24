// Planar over-center draw latch prototype. Units mm.
// Two coupons represent case and lid mounting surfaces.
// Tool-free actuation after assembly; M3 pivot/keeper hardware required.
// No claim of load, preload or drop resistance.
part="assembly"; // [assembly,body,catch,lever,link]
angle=196; // closed stop candidate; 180 is dead centre
keeper_gap=32.5;
link_len=40.8;
lever_arm=9;
pivot=[24,20];
lever_z=4.5;
link_z=11.5;
hole=3.4;
slot=4.0;
$fn=48;
e=0.02;
module bore(x,y,h=4){translate([x,y,-e])cylinder(d=hole,h=h+2*e);}
module body(){
 difference(){
  union(){
   cube([38,40,4]);
   translate([5.7,8.9,4-e])cylinder(r=2.2,h=4.5+e);
  }
  bore(24,20);
  for(x=[6,32])for(y=[4,36])bore(x,y);
 }
}
module catch(){
 difference(){
  union(){cube([26,24,4]);translate([13.2,12,4-e])cylinder(d=10,h=7+e);}
  bore(13.2,12,11);
  for(x=[4,22])for(y=[4,20])bore(x,y);
 }
}
module lever(){
 difference(){
  linear_extrude(height=4)hull(){circle(r=5);translate([19,0])circle(r=3.5);}
  bore(0,0);bore(lever_arm,0);
 }
}
module link(){
 difference(){
  linear_extrude(height=4) hull(){circle(r=4.8);translate([link_len,0])circle(r=5.2);}
  bore(0,0);
  // Diagonal opening toward pivot and the lower edge. Tension loads
  // the uncut far side of the slot; unload before removing by hand.
  translate([0,0,-e])linear_extrude(height=4+2*e)hull(){
   translate([link_len,0])circle(d=slot);
   translate([link_len-6,-9])circle(d=slot);
  }
 }
}
function bx(a)=pivot[0]+lever_arm*cos(a);
function by(a)=pivot[1]+lever_arm*sin(a);
function cx(g)=pivot[0]+g;
function theta(a,g)=atan2(pivot[1]-by(a),cx(g)-bx(a));
module moving_lever(a){translate([pivot[0],pivot[1],lever_z])rotate([0,0,a])lever();}
module moving_link(a,g,rot=undef){
 translate([bx(a),by(a),link_z])rotate([0,0,is_undef(rot)?theta(a,g):rot])link();
}
module moving_catch(g){translate([cx(g)-13.2,pivot[1]-12,0])catch();}
module pin(x,y,z,h){translate([x,y,z])cylinder(d=3,h=h);}
if(part=="body")body();
else if(part=="catch")catch();
else if(part=="lever")translate([5,5,0])lever();
else if(part=="link")translate([4.8,5.2,0])link();
else if(part=="assembly"){
 color("#353C41")body();
 color("#353C41")moving_catch(keeper_gap);
 color("#9DACB4")moving_lever(angle);
 color("#C69A61")moving_link(angle,keeper_gap);
 color("silver"){
  pin(pivot[0],pivot[1],0,9);
  pin(bx(angle),by(angle),lever_z,11);
  pin(cx(keeper_gap),pivot[1],0,16);
 }
}
