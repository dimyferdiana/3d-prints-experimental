// Sidewall surrogate, rotary hook and removable safety screw.
// This is a positive-retention swing hook, not a tensioning over-center latch.
part="assembly"; // [assembly,body,lid,hook]
angle=0;
$fn=64;
e=0.02;
pivot_x=10;
pivot_y=12;
reach=28;
hole=3.4;
hook_throat=3.8;
module body(){
  difference(){
    cube([28,24,4]);
    for(x=[10,20]) translate([x,12,-e]) cylinder(h=4+2*e,d=hole);
  }
}
module lid(){
  difference(){
    cube([20,24,4]);
    translate([9.2,12,-e]) cylinder(h=4+2*e,d=hole);
  }
}
module hook(){
  difference(){
    linear_extrude(height=4) hull(){
      circle(r=6);translate([reach,0]) circle(r=6.5);
    }
    for(x=[0,10]) translate([x,0,-e]) cylinder(h=4+2*e,d=hole);
    // Arcuate exit path follows the keeper shank as hook rotates CCW.
    // Annular sector plus rounded closed end.
    translate([0,0,-e]) linear_extrude(height=4+2*e)
      polygon(concat(
        [for(a=[-23:1:0]) [(reach+hook_throat/2)*cos(a),(reach+hook_throat/2)*sin(a)]],
        [for(a=[0:-1:-23]) [(reach-hook_throat/2)*cos(a),(reach-hook_throat/2)*sin(a)]]));
    translate([reach,0,-e]) cylinder(h=4+2*e,d=hook_throat,$fn=48);
  }
}
module swing(a){translate([pivot_x,pivot_y,4.4])rotate([0,0,a])hook();}
module pins(){
  for(x=[10,38]) translate([x,12,0]) cylinder(h=10,d=3);
}
if(part=="body")body();
else if(part=="lid")lid();
else if(part=="hook")translate([6,6.5,0])hook();
else if(part=="assembly"){
  color("#3C4246")body();
  color("#3C4246")translate([28.8,0,0])lid();
  color("#9FAFBC")swing(angle);
  color("silver")pins();
}
