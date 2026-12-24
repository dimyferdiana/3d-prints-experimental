// Sony coupon v0.4: manual pull-to-close / pull-to-open, retained cantilever.
// All assembly dimensions mm. Uses the existing hinged fixture (not full case).
use <hinged-flex-fixture.scad>
part="beam"; // [beam,assembly,beam-lid,beam-shell]
angle=0;
pull=0; // assumed tip displacement mm, not material simulation
$fn=48;
e=.03;
L=28; thickness=1.6;
function u(z)=max(0,min(1,(z-12)/L));
function shift(z,d)=d*u(z)*u(z)*(3-u(z))/2;
module slice_at(z,d){translate([11,-8-shift(z,d),z])cube([8,thickness,.08]);}
module flex(d=0){
 difference(){
  union(){
   translate([8,-8,5])cube([14,5,7.04]);
   // Flat outer face; inner root step remains and must be assessed for fatigue.
   for(z=[12:1:39])hull(){slice_at(z,d);slice_at(z+1,d);}
   // Hook underside above ledge Z34; 1 mm nominal lateral capture.
   // Overlap with leaf via stepped displacement at hook base.
   translate([11,-8-shift(34.5,d),34.5])cube([8,4,2.2]);
   // Finger lip extends sideways and above hook.
   translate([8,-8-shift(38,d),38])cube([14,1.8,2.5]);
  }
  for(x=[11,19])translate([x,-8-e,8])rotate([-90,0,0])cylinder(d=3.4,h=5+2*e);
 }
}
module print_beam(){translate([-8,40.5,8])rotate([90,0,0])flex(0);}
if(part=="beam")print_beam();
else if(part=="beam-lid")intersection(){flex(pull);move_lid(angle);}
else if(part=="beam-shell")intersection(){flex(pull);shellfixture();}
else if(part=="assembly"){color("#343c40")shellfixture();color("#899299")move_lid(angle);color("#db9953")flex(pull);}
