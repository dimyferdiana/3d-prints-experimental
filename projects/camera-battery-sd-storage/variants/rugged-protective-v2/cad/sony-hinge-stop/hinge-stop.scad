// Sony 3U pair of integral hinge stops, engineering fit prototype, mm.
// Preserves v0.1 retainer lid and existing hinge pin geometry.
// Angles around hinge axis: closed lug lead 125 deg, fixed face 15 deg.
// At -110 deg the nominal radial faces meet. No strength / load rating.
use <../sony-fw50/sony-fw50-master.scad>
use <../sony-retainer/retainer.scad>
part="assembly"; // [assembly,shell,lid,shell-coupon,lid-coupon]
angle=-110;
$fn=48;
stop_x=[4.5,77];
stop_w=4.5;
axis_y=91.5;axis_z=44.8;
function pt(r,a)=[r*cos(a),r*sin(a)];
module sector(x,a,b,r0,r1){
 n=ceil((b-a)/1.5);
 translate([x,axis_y,axis_z])multmatrix([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1]])
 linear_extrude(stop_w)
 polygon(concat([for(i=[0:n])pt(r1,a+(b-a)*i/n)],[for(i=[n:-1:0])pt(r0,a+(b-a)*i/n)]));
}
module fixed_stops(){intersection(){union(){for(x=stop_x)sector(x,191,375,3.5,8.5);}translate([0,84.5,0])cube([86,25,55]);}}
module lid_stops(){intersection(){union(){for(x=stop_x)sector(x,125,155,3.5,8.5);}translate([0,0,0])cube([86,110,49.5]);}}
module stopped_shell(){union(){shell();fixed_stops();}}
module stopped_lid(){union(){revised_lid();lid_stops();}}
module rotate_top(a){translate([0,axis_y,axis_z])rotate([a,0,0])translate([0,-axis_y,-axis_z])children();}
module assembly(){color("#333b41")stopped_shell();color("#819098")contents();
 rotate_top(angle){color("#333b41")stopped_lid();color("#9da9b0")plate();color("#ca9456")for(i=[0:2])world_pad(i);}
}
module coupon_clip(){intersection(){children();translate([3.5,79,33])cube([30.5,24,19]);}}
if(part=="shell")stopped_shell();
else if(part=="lid")translate([0,95.5,49.5])rotate([180,0,0])stopped_lid();
else if(part=="shell-coupon")translate([-3.5,-79,-33])coupon_clip()stopped_shell();
else if(part=="lid-coupon")translate([-3.5,98,49.5])rotate([180,0,0])coupon_clip()stopped_lid();
else if(part=="assembly")assembly();
