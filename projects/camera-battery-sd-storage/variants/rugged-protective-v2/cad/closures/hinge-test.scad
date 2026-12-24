// Replaceable-pin hinge test. Units mm. Separate leaves, no glue.
// Flat/open reference: 0 degrees; folded/closed: 180 degrees.
part="assembly"; // [assembly,body,lid]
angle=0;
bore=3.4;
$fn=48;
e=0.02;
module barrel(x,w) {
  translate([x,0,5]) rotate([0,90,0]) cylinder(h=w,r=4.5);
}
module leaf(side,segments) {
  difference(){
    union(){
      translate([0,side<0?-22:8,0]) cube([24,14,3]);
      for(s=segments) hull(){
        barrel(s[0],s[1]);
        translate([s[0],side<0?-9:8,0]) cube([s[1],1.2,3]);
      }
    }
    translate([-e,0,5]) rotate([0,90,0]) cylinder(h=24+2*e,d=bore);
    for(x=[5,19]) translate([x,side*16,-e]) cylinder(h=3+2*e,d=3.4);
  }
}
module body(){leaf(-1,[[0,7.5],[16.5,7.5]]);}
module lid(){leaf(1,[[8,8]]);}
module moving(a){translate([0,0,5]) rotate([a,0,0]) translate([0,0,-5]) lid();}
if(part=="body") translate([0,22,0]) body();
else if(part=="lid") translate([0,4.5,0]) lid();
else if(part=="assembly"){color("#353A3D")body();color("#A0B4BA")moving(angle);}
