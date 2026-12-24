// Hinged geometry fixture for flex coupon. Experimental; mm.
use <captive-flex-coupon.scad>
part="assembly"; // [shell,lid,beam,assembly,closed-intersection]
angle=0; // lid rotates about rear X axis
$fn=40; e=.02;
module barrel(x,len){translate([x,55,29])rotate([0,90,0])cylinder(d=7,h=len);}
module shellfixture(){
 difference(){
 union(){
  intersection(){shell();cube([30,5,28]);} // face y=-3 retained separately below
  intersection(){shell();translate([0,-3,0])cube([30,7,28]);}
  for(x=[0,26])translate([x,4,0])cube([4,50,28]);
  for(x=[0,22])hull(){barrel(x,8);translate([x,52,23])cube([8,2,3]);}
 }
 translate([-1,55,29])rotate([0,90,0])cylinder(d=3.4,h=32);
 }
}
module lidfixture(){
 difference(){
 union(){
  translate([0,0,28])lid();
  // Connector to rear hinge clears shell sides; 0.4 mm gap above shell rails.
  translate([8.5,4,28.4])cube([13,50,3]);
  hull(){barrel(8.5,13);translate([8.5,50,28.4])cube([13,4,3]);}
 }
 translate([-1,55,29])rotate([0,90,0])cylinder(d=3.4,h=32);
 }
}
module move_lid(a){translate([0,55,29])rotate([a,0,0])translate([0,-55,-29])lidfixture();}
module placed_beam(){translate([8,-6,5])rotate([90,0,0])mirror([0,0,1])beam();}
if(part=="shell")shellfixture();else if(part=="lid")lidfixture();else if(part=="beam")beam();else if(part=="closed-intersection")intersection(){shellfixture();move_lid(angle);}else if(part=="assembly"){color("gray")shellfixture();color("silver")move_lid(angle);color("orange")placed_beam();}
