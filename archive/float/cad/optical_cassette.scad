// My first holder lets me swap the camera and photodiode plates. Units in mm.
// Select: "cradle", "sleeve", "camera_plate", "photodiode_plate", "filter_ring"
part = "cradle";
$fn = 48;

// Measure the actual optical cell before printing. Default accepts a nominal
// 12.5 mm square, 45 mm tall cuvette with 0.6 mm clearance per side.
cell_width = 12.5;
cell_height = 45;
fit_clearance = 0.6;
wall = 4;
floor = 3;
light_height = 22;
port_d = 6;
mount_hole_d = 3.2; // M3 clearance
plate_size = 28;
plate_thickness = 3;
plate_hole_spacing = 20;
filter_d = 25; // placeholder: measure actual filter
filter_thickness = 2;

inside = cell_width + 2*fit_clearance;
outside = inside + 2*wall;
body_height = cell_height + floor;

// Cradle: open top, 90-degree optical paths, external mounting feet.
module cradle() {
  difference() {
    union() {
      cube([outside, outside, body_height], center=false);
      translate([-8,-4,0]) cube([outside+16, outside+8, floor]);
    }
    translate([wall,wall,floor]) cube([inside,inside,cell_height+1]);
    // Excitation axis through X wall, detection axis through Y wall.
    translate([-1,outside/2,light_height])
      rotate([0,90,0]) cylinder(d=port_d,h=outside+2);
    translate([outside/2,-1,light_height])
      rotate([-90,0,0]) cylinder(d=port_d,h=outside+2);
    for (x=[-4,outside+4], y=[0,outside])
      translate([x,y,-1]) cylinder(d=mount_hole_d,h=floor+2);
  }
}

// Removable dark sleeve; intended to block stray light around the cradle.
module sleeve() {
  sleeve_gap = 0.7;
  sleeve_wall = 2.5;
  sleeve_outer = outside + 2*(sleeve_gap+sleeve_wall);
  difference() {
    cube([sleeve_outer,sleeve_outer,body_height+2],center=false);
    translate([sleeve_wall,sleeve_wall,-1])
      cube([outside+2*sleeve_gap,outside+2*sleeve_gap,body_height+4]);
    translate([-1,sleeve_outer/2,light_height])
      rotate([0,90,0]) cylinder(d=port_d,h=sleeve_outer+2);
    translate([sleeve_outer/2,-1,light_height])
      rotate([-90,0,0]) cylinder(d=port_d,h=sleeve_outer+2);
  }
}

// Both detector plates use one mounting pattern. Final sensor interface
// depends on the measured camera PCB, lens, and photodiode board.
module plate(aperture_d) {
  difference() {
    cube([plate_size,plate_size,plate_thickness],center=true);
    cylinder(d=aperture_d,h=plate_thickness+2,center=true);
    for (x=[-plate_hole_spacing/2,plate_hole_spacing/2],
         y=[-plate_hole_spacing/2,plate_hole_spacing/2])
      translate([x,y,0]) cylinder(d=mount_hole_d,h=plate_thickness+2,center=true);
  }
}

module filter_ring() {
  difference() {
    cylinder(d=filter_d+8,h=filter_thickness+2);
    translate([0,0,-1]) cylinder(d=filter_d-2,h=filter_thickness+4);
    // Recess is deliberately shallow; retain the real filter with a cap or tape
    // after the actual filter dimensions are known.
    translate([0,0,2]) cylinder(d=filter_d+0.4,h=filter_thickness+1);
  }
}

if (part=="cradle") cradle();
else if (part=="sleeve") sleeve();
else if (part=="camera_plate") plate(8);
else if (part=="photodiode_plate") plate(4);
else if (part=="filter_ring") filter_ring();
