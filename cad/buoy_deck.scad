// My first deck idea used two floats. Dimensions in mm.
// Select: "deck", "strap", "assembly". Float shapes are fit references only.
part = "deck";
$fn = 48;

deck_length = 220;
deck_width = 130;
deck_thickness = 5;
enclosure_length = 150; // measure selected enclosure
enclosure_width = 90;
float_diameter = 75; // measure selected foam/PVC floats
float_length = 180;
float_centers = 180;
strap_width = 18;
strap_thickness = 5;
bolt_d = 5.2; // M5 clearance

module deck() {
  difference() {
    union() {
      cube([deck_length,deck_width,deck_thickness],center=true);
      // broad tether boss integrated at one end
      translate([deck_length/2-12,0,deck_thickness/2])
        cylinder(d=26,h=6);
    }
    // Four generic enclosure mounting slots. Reposition after enclosure is chosen.
    for (x=[-enclosure_length/2+12,enclosure_length/2-12],
         y=[-enclosure_width/2+12,enclosure_width/2-12])
      translate([x,y,0]) cylinder(d=bolt_d,h=deck_thickness+2,center=true);
    translate([deck_length/2-12,0,deck_thickness/2-1])
      cylinder(d=8,h=9);
    // Float strap mounting holes along both long sides.
    for (x=[-float_length/3,float_length/3], y=[-deck_width/2+9,deck_width/2-9])
      translate([x,y,0]) cylinder(d=bolt_d,h=deck_thickness+2,center=true);
  }
}

module strap() {
  // Flat printable tie bar. Use two bars per float, with compatible straps.
  difference() {
    cube([strap_width,58,strap_thickness],center=true);
    for (y=[-22,22]) translate([0,y,0])
      cylinder(d=bolt_d,h=strap_thickness+2,center=true);
  }
}

module assembly() {
  color("orange") deck();
  for (y=[-float_centers/2,float_centers/2])
    color("lightblue",0.5)
      translate([0,y,-float_diameter/2-deck_thickness/2])
        rotate([0,90,0]) cylinder(d=float_diameter,h=float_length,center=true);
  color("gray",0.5)
    translate([0,0,deck_thickness/2+23])
      cube([enclosure_length,enclosure_width,46],center=true);
}

if (part=="deck") deck();
else if (part=="strap") strap();
else if (part=="assembly") assembly();
