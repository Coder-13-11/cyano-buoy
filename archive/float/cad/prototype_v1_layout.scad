// I'm using this ring to check spacing. The mounts still need work before printing.
// Purchased foam and case envelopes are references, not printable float shells.
// Units: mm. Set part to assembly, left_panel, right_panel, splice, foot, coupon.
part = "assembly";
$fn = 64;
outer_d = 360; inner_d = 180; foam_h = 60;
deck_l = 320; deck_w = 160; skin_h = 4; rib_h = 6; foot_h = 8;
deck_z = foam_h + foot_h + rib_h;
m4 = 4.5;

assert(deck_l/2 <= 160 && deck_w <= 160);
assert(sqrt(pow(deck_l/2,2)+pow(deck_w/2,2)) < outer_d/2);

module slot(l,w,h) {
  hull() for(x=[-(l-w)/2,(l-w)/2]) translate([x,0,0]) cylinder(d=w,h=h);
}

module deck_whole() {
  difference() {
    union() {
      translate([-deck_l/2,-deck_w/2,deck_z]) cube([deck_l,deck_w,skin_h]);
      for(y=[-75,0,75]) translate([-deck_l/2,y-2.5,deck_z-rib_h])
        cube([deck_l,5,rib_h+0.1]);
      for(x=[-130,-80,-12,12,80,130])
        translate([x-3,-deck_w/2,deck_z-rib_h]) cube([6,deck_w,rib_h+0.1]);
    }
    // Flat splice land under the panel skins; no ribs in this pocket.
    translate([-21,-71,deck_z-rib_h-1]) cube([42,142,rib_h+1]);
    for(x=[-12,12],y=[-55,55]) translate([x,y,deck_z-1])
      cylinder(d=m4,h=skin_h+2);
    for(x=[-130,130],y=[-55,55]) translate([x,y,foam_h-1])
      cylinder(d=m4,h=foot_h+rib_h+skin_h+2);
    // Four slots for local 10 mm foam-retention straps at y +/-70.
    for(x=[-45,45],y=[-70,70]) translate([x,y,deck_z-rib_h-1])
      rotate([0,0,90]) slot(12,3,rib_h+skin_h+2);
  }
}

module panel(left=true) {
  // Return one panel in print coordinates: flat top face on the print bed,
  // ribs upward. First fit coupon decides hole compensation.
  translate([left ? 160 : 0,80,deck_z+skin_h]) rotate([180,0,0])
    intersection() {
      deck_whole();
      translate([left ? -160 : 0,-80,0]) cube([160,160,deck_z+skin_h+1]);
    }
}

module splice() {
  difference() {
    translate([-20,-70,0]) cube([40,140,6]);
    for(x=[-12,12],y=[-55,55]) translate([x,y,-1]) cylinder(d=m4,h=8);
  }
}

module foot() {
  difference() {
    translate([-27.5,-20,0]) cube([55,40,foot_h]);
    translate([0,0,-1]) cylinder(d=m4,h=foot_h+2);
    // Underside nut recess: measure real M4 locknut before printing.
    translate([0,0,-0.1]) cylinder(d=8.5,h=5.6,$fn=6);
  }
}

module coupon() {
  difference() {
    cube([60,35,6]);
    translate([10,12,-1]) cylinder(d=3.4,h=8);
    translate([25,12,-1]) cylinder(d=4.5,h=8);
    translate([45,12,-1]) slot(12,3,8);
  }
}

module foam() {
  difference() {
    cylinder(d=outer_d,h=foam_h);
    translate([0,0,-1]) cylinder(d=inner_d,h=foam_h+2);
  }
}

module assembly() {
  color([0.3,0.65,0.75,0.5]) foam();
  color("orange") deck_whole();
  color("gray") translate([0,0,deck_z-rib_h]) splice();
  for(x=[-130,130],y=[-55,55]) color("gray") translate([x,y,foam_h]) foot();
  // Box-only keep-out envelopes. Not detailed purchased or printed products.
  color([0.7,0.75,0.8,0.8]) translate([-155,-62.5,deck_z+skin_h])
    cube([180,125,80]);
  color([0.3,0.35,0.4,0.75]) translate([45,-50,deck_z+skin_h])
    cube([110,100,110]);
}

if(part=="assembly") assembly();
else if(part=="left_panel") panel(true);
else if(part=="right_panel") panel(false);
else if(part=="splice") splice();
else if(part=="foot") foot();
else if(part=="coupon") coupon();
