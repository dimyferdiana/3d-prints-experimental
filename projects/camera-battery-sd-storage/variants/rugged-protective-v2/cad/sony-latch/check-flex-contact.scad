// Rigid undeformed interference samples; not a flex or swept-motion simulation.
use <hinged-flex-fixture.scad>
angle=0;
intersection(){move_lid(angle);placed_beam();}
