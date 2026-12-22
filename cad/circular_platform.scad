// My November 29, 2026 sketch with four spokes and a sensor in the middle.
// Units mm. Layout study only: not verified for fabrication or flotation.
// Select "assembly", "carrier", or "quadrant". Foam is purchased material.
part = "assembly";
$fn = 120;
outer_d = 300;
inner_d = 180;
foam_h = 40;
carrier_h = 5;
spoke_w = 24;
tray_l = 130;
tray_w = 100;
case_l = 120; // placeholder, measure selected gasketed case
case_w = 90;
case_h = 60;
case_hole_x = 100;
case_hole_y = 70;
m4_clearance = 4.5;

assert(inner_d < outer_d && tray_l < inner_d);

module annulus(od,id,h) {
  difference() {
    cylinder(d=od,h=h);
    translate([0,0,-1]) cylinder(d=id,h=h+2);
  }
}

module carrier() {
  difference() {
    union() {
      annulus(outer_d,inner_d,carrier_h);
      // Four spokes connect ring to the central tray.
      for(a=[0,90,180,270]) rotate([0,0,a])
        translate([0,-spoke_w/2,0])
          cube([inner_d/2+8,spoke_w,carrier_h]);
      translate([-tray_l/2,-tray_w/2,0])
        cube([tray_l,tray_w,carrier_h]);
    }
    // Case mounting positions are placeholders, not a drilling template.
    for(x=[-case_hole_x/2,case_hole_x/2],y=[-case_hole_y/2,case_hole_y/2])
      translate([x,y,-1]) cylinder(d=m4_clearance,h=carrier_h+2);
    // Two holes per ring quadrant for straps or fasteners.
    for(a=[35,55,125,145,215,235,305,325]) rotate([0,0,a])
      translate([(outer_d+inner_d)/4,0,-1])
        cylinder(d=m4_clearance,h=carrier_h+2);
  }
}

module assembly() {
  color("lightblue",0.65) translate([0,0,-foam_h])
    annulus(outer_d,inner_d,foam_h);
  color("orange") carrier();
  // Purchased enclosure envelope, not a printable watertight enclosure.
  color("gray",0.65) translate([-case_l/2,-case_w/2,carrier_h])
    cube([case_l,case_w,case_h]);
}

if(part=="carrier") carrier();
else if(part=="assembly") assembly();
else if(part=="quadrant") {
  // Fit/layout check only. No joints: do not fabricate quadrants as a frame.
  intersection() {
    carrier();
    translate([0,0,-1]) cube([outer_d,outer_d,carrier_h+2]);
  }
}
