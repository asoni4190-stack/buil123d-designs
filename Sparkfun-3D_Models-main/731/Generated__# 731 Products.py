# 731 Products

from build123d import *
from ocp_vscode import show
l= 29
b=12
rex=2.7
with BuildPart() as part:
    with BuildSketch() as rect:
        RectangleRounded(l, b, radius=0.5)
    extrude(amount=rex)
  
    # now pins
    with BuildSketch(Plane.XY.offset(rex)) as rect:
        with Locations((3,0 )):
              RectangleRounded(21,11, radius= 0.5)            
    extrude(amount=3)
# #pins
    # fillet all edges
    # # fillet(part.edges(), radius=0.5)
    bottom_face = part.faces().sort_by(Axis.Z)[0]
    fillet(bottom_face.edges(), radius=0.5)

    bottom_face = part.faces().sort_by(Axis.Z)[-1]
    fillet(bottom_face.edges(), radius=0.5)

    # bottom_face = part.faces().sort_by(Axis.Z)[-2]13
    # fillet(bottom_face.edges(), radius=0.5)8
    fillet(part.edges()[13], radius= 0.25)
    fillet(part.edges()[8], radius= 0.24999)

#unlooped code
show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '731_generated.stl')