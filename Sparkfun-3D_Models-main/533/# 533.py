# 533
from build123d import *
from ocp_vscode import show

with BuildPart() as part:
    # 5mm radius sphere
    Sphere(1.5, arc_size1=0, arc_size2=90)
    part.part = part.part.moved(Location((0, 0, 1.1999+2.6+0.75)))
with BuildPart() as part2:
    # cylinder: radius=5, height=10, sketch centered at origin
    with BuildSketch(Plane.XY.offset(1.2)) as sk:
        Circle(1.5)
    extrude(amount=2.6)
    # bottom of glass
    with BuildSketch(Plane.XY.offset(1.2)) as sk:
        Circle(1.9)

    extrude(amount=-1.2)
    # cutout
    with BuildSketch(Plane.XY.offset(1.2)) as sk:
        with BuildLine():
            RadiusArc((1.5,  1.1662), (1.5, -1.1662), radius=1.9)
            Line((1.5, -1.1662), (1.5, 1.1662))  # closing line
        make_face()
    extrude(amount=-1.2, mode= Mode.SUBTRACT)
    #end of light bulb

# source file corrupt, showing zero volume


with BuildPart() as part3:
    with BuildSketch(Plane.XZ.offset(0)) as sk:
        with BuildLine():
            Polyline(
                (-0.6548, -5.1),
                (-0.6548, -0.7141),
                (-0.464,  -0.7141),
                (-0.464,  -0.3876),
                (-0.6548, -0.3876),
                (-0.6548,  1.5513),
                ( 0.4821,  1.5513),
                (-0.6659,  2.3668),
                (-0.6659,  2.6172),
                (-1.0379,  2.6172),
                (-1.0379, -0.3876),
                (-1.2287, -0.3876),
                (-1.2287, -0.7141),
                (-1.0379, -0.7141),
                (-1.0379, -5.1),
                close=True
            )
        make_face()
    extrude(amount=0.5/2, both=True)

    with BuildSketch(Plane.XZ.offset(0)) as sk:
        with BuildLine():
            Polyline(
                ( 1.0379, -4.0),
                ( 1.0379, -0.7141),
                ( 1.2287, -0.7141),
                ( 1.2287, -0.3876),
                ( 1.0379, -0.3876),
                ( 1.0379,  2.2604),
                ( 0.2941,  2.7888),
                ( 0.236,   2.7069),
                (-0.3857,  2.7069),
                (-0.5127,  2.7967),
                (-0.5659,  2.7967),
                (-0.5659,  2.4185),
                ( 0.6548,  1.5513),
                ( 0.6548, -0.3876),
                ( 0.464,  -0.3876),
                ( 0.464,  -0.7141),
                ( 0.6548, -0.7141),
                ( 0.6548, -4.0),
                close=True
            )
        make_face()
    extrude(amount=0.5/2, both=True)

    with BuildSketch(Plane.XY.offset(2.807)) as sk:
        with Locations((-0.061,0)):
            Circle(0.189)
    extrude(amount=-0.2)
show(part, part2,part3, alphas=[0.8, 0.8, 1])
export_stl(part.part, '533_generated.stl')