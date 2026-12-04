#8776
from build123d import *
from ocp_vscode import show

with BuildPart() as part: 
    #base
    with BuildSketch(Plane.XZ.offset(0.0)) as sk:
        with BuildLine():
            Polyline(
                (-2.1,    1.4211),
                (-2.6,    1.4211),
                (-2.6,   -1.4211),
                (-2.1,   -1.4211),
                (-1.3657, -2.1),
                (-1.3657, -2.6),
                ( 1.3657, -2.6),
                ( 1.3657, -2.1),
                ( 2.1,   -1.4211),
                ( 2.6,   -1.4211),
                ( 2.6,    1.4211),
                ( 2.1,    1.4211),
                ( 1.3657,  2.1),
                ( 1.3657,  2.6),
                (-1.3657,  2.6),
                (-1.3657,  2.1),
                close=True
            )
        make_face()
    extrude(amount=-0.8)
    fillet(part.faces().sort_by(Axis.Y)[-1].edges(), radius=0.2)

    with BuildSketch(Plane.XZ.offset(-0.8)) as sk:
        with BuildLine():
            Polyline(
                (-1.0676,  1.85),
                ( 1.0676,  1.85),
                ( 1.85,    1.0676),
                ( 1.85,   -1.0676),
                ( 1.0676, -1.85),
                (-1.0676, -1.85),
                (-1.85,   -1.0676),
                (-1.85,    1.0676),
                close=True
            )
        make_face()
    extrude(amount=-0.8)
    fillet(part.faces().sort_by(Axis.Y)[-1].edges(), radius=0.2)


    with BuildSketch(Plane.XZ.offset(-1.6)) as cir:
        Circle(1.1)
    extrude(amount=-0.4)
#leg
    with BuildSketch(Plane.XY.offset(-2.1)) as sk:
        with BuildLine():
            Line((1.2657, 0.25), (2.645, 0.25))
            RadiusArc((2.645, 0.25), (2.75, 0.145), radius=0.105)
            Line((2.75, 0.145), (2.75, 0.105))
            RadiusArc((2.75, 0.105), (2.755, 0.1), radius=0.005)
            Line((2.755, 0.1), (3.2, 0.1))
            Line((3.2, 0.1), (3.2, 0.0))
            Line((3.2, 0.0), (2.755, 0.0))
            RadiusArc((2.755, 0.0), (2.65, 0.105), radius=0.105)
            Line((2.65, 0.105), (2.65, 0.145))
            RadiusArc((2.65, 0.145), (2.645, 0.15), radius=0.005)
            Line((2.645, 0.15), (1.2657, 0.15))
            Line((1.2657, 0.15), (1.2657, 0.25))  # closing line
        make_face()
    extrude(amount=0.5)
    mirror(about=Plane.YZ)
    mirror(about=Plane.XY)
#neext paer
    with BuildSketch(Plane.ZX.offset(0.0)) as sk:
        with BuildLine():
            Line((3.8, -4.0), (3.8, 4.0))
            RadiusArc((3.8, 4.0), (-3.8, 4.0), radius=-3.8)
            Line((-3.8, 4.0), (-3.8, -4.0))
            RadiusArc((-3.8, -4.0), (3.8, -4.0), radius=-3.8)  # closing arc
        make_face()

    extrude(amount=-1.6)

# circle cut
    with BuildSketch(Plane.ZX.offset(0.0)) as sk:
        with Locations((0,4.191),(0,-4.191)):
            Circle(1.4)


    extrude(amount=-1.6, mode=Mode.SUBTRACT)

show(part)

export_stl(part.part, '8776_generated.stl')