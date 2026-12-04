#94 Products

from build123d import *
from ocp_vscode import show
l=5
b=3.2
bh= .5
bcfr= .1
l2= 4.9
b2= 3.1
filr= 0.4
top_face_fillet= 0.15
with BuildPart() as part: 
    #base rectangle
    with BuildSketch() as base:
        Rectangle(l,b)
        chamfer(base.vertices(), length=bcfr)
    extrude(amount= bh)
#upper rectangle
    with BuildSketch(Plane.XY.offset(bh)) as base2:
        Rectangle(l2,b2)
        fillet(base2.vertices(), radius=filr)
    extrude(amount= bh)
# fillet on top face 
    topfill= part.faces().sort_by(Axis.Z)[-1]
    fillet (topfill.edges(), radius=top_face_fillet)
#bottom cutout
    with BuildSketch() as bcut:
        Rectangle(l,1.6)
        Rectangle(2.6,b)
        
    extrude(amount= 0.05, mode= Mode.SUBTRACT)
    #chamfer on edge
chamfer(part.edges()[97], length=0.2)

show(part)

vol = part.part.volume

print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '94_generated.stl')