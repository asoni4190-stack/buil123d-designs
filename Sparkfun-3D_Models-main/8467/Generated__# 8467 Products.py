# 8467 Products

from build123d import *
from ocp_vscode import show
r1= 10
r2= 1.1
rex= 1.6
n1 = -2.984

with BuildPart() as part:
    with BuildSketch() as rect:
        # with Locations((0, 0)):
        Circle(r1)
    extrude(amount=rex)
    # now pins
    with BuildSketch(Plane.XY.offset(0)) as rect:
        with Locations(        ( 0.0,    7.493),
        (-6.502, -3.759),
        ( 0.0,   -7.493),
        ( 6.502, -3.759),):
            Circle(r2)
    extrude(amount=rex, mode= Mode.SUBTRACT)
#pins 
    with BuildSketch(Plane.XY.offset(rex)) as sk:
        with BuildLine():
            Polyline(
                (-4.188, -2.7511),
                (-4.478, -2.2488),
                (-3.612, -1.7489),
                (-3.322, -2.2512),
                close=True
            )
        make_face()
        with BuildLine():
            Polyline(
                (-0.29, -5.0),
                (-0.29, -4.0),
                ( 0.29, -4.0),
                ( 0.29, -5.0),
                close=True
            )
        make_face()
        with BuildLine():
            Polyline(
                (4.188, -2.7511),
                (3.322, -2.2512),
                (3.612, -1.7489),
                (4.478, -2.2488),
                close=True
            )
        make_face()
    extrude(amount=0.45)

#bigger block base
    with BuildSketch(Plane.XY.offset(rex)) as sk:
        with BuildLine():
            Polyline(
                ( 1.6, -1.3),
                ( 1.6,  1.3),
                (-1.6,  1.3),
                (-1.6, -1.3),
                close=True
            )
        make_face()
    extrude(amount=0.6)
#block on block
    with BuildSketch(Plane.XY.offset(rex+0.6)) as sk:
        with BuildLine():
            Polyline(
                (-1.6, -1.0),
                (-1.6,  1.0),
                ( 1.6,  1.0),
                ( 1.6, -1.0),
                close=True
            )
        make_face()
    extrude(amount=0.5)
#unlooped code
show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  

# vol diff = 0%
export_stl(part.part, '8467_generated.stl')