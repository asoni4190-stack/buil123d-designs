# 527 
from build123d import *
from ocp_vscode import show



with BuildPart() as part:


# main core
    with BuildSketch(Plane.YZ.offset(-5.0)) as sk:
        with BuildLine():
            Polyline(
                ( 4.5,    2.25),
                ( 4.4937, -2.25),
                (-4.2954, -2.25),
                (-4.5,    -0.8),
                (-4.5,    -0.25),
                (-4.2954,  2.25),
                close=True
            )
        make_face()
    extrude(amount=10)

    with BuildSketch(Plane.XY.offset(2.25)) as sk:
        with BuildLine():
            Polyline(
                (-3.9,  4.5),
                (-3.9,  3.7386),
                (-4.0,  3.5893),
                (-4.0,  -2.0),
                ( 4.0,  -2.0),
                ( 4.0,  3.5893),
                ( 3.9,  3.7386),
                ( 3.9,  4.5),
                close=True
            )
        make_face()
    extrude(amount=-0.5, mode= Mode.SUBTRACT)

# upper clip

    with BuildSketch(Plane.XY.offset(2.25)) as sk:
        with BuildLine():
            Line((-4.0, -2.0), (4.0, -2.0))
            Line((4.0, -2.0), (4.0, 3.5893))
            Line((4.0, 3.5893), (3.9, 3.7386))
            Line((3.9, 3.7386), (3.9, 4.5))
            Line((3.9, 4.5), (5.0, 4.5))
            Line((5.0, 4.5), (5.0, 8.5))
            Line((5.0, 8.5), (4.6, 8.5))
            RadiusArc((4.6, 8.5), (4.5, 8.6), radius=0.1)
            Line((4.5, 8.6), (4.5, 9.8062))
            RadiusArc((4.5, 9.8062), (4.6, 9.9062), radius=0.1)
            Line((4.6, 9.9062), (5.0, 9.9062))
            Line((5.0, 9.9062), (5.0, 10.75))
            RadiusArc((5.0, 10.75), (4.75, 11.0), radius=-0.25)
            Line((4.75, 11.0), (-4.75, 11.0))
            RadiusArc((-4.75, 11.0), (-5.0, 10.75), radius=-0.25)
            Line((-5.0, 10.75), (-5.0, 9.9062))
            Line((-5.0, 9.9062), (-4.6, 9.9062))
            RadiusArc((-4.6, 9.9062), (-4.5, 9.8062), radius=0.1)
            Line((-4.5, 9.8062), (-4.5, 8.6))
            RadiusArc((-4.5, 8.6), (-4.6, 8.5), radius=0.1)
            Line((-4.6, 8.5), (-5.0, 8.5))
            Line((-5.0, 8.5), (-5.0, 4.5))
            Line((-5.0, 4.5), (-3.9, 4.5))
            Line((-3.9, 4.5), (-3.9, 3.7386))
            Line((-3.9, 3.7386), (-4.0, 3.5893))
            Line((-4.0, 3.5893), (-4.0, -2.0))  # closing line
        make_face()
    extrude(amount=-0.5)
# first slot 
    with BuildSketch(Plane.XY.offset(2.25)) as sk:
        with BuildLine():
            Line((-1.625, 4.5), (-2.375, 4.5))
            RadiusArc((-2.375, 4.5), (-2.375, 3.5), radius=-0.5)
            Line((-2.375, 3.5), (-1.625, 3.5))
            RadiusArc((-1.625, 3.5), (-1.625, 4.5), radius=-0.5)  # closing arc
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=-0.5, mode=Mode.SUBTRACT)
#big hole 
    with BuildSketch(Plane.XY.offset(2.25)) as sk:
        with Locations((0, 8.5)):
            Circle(1.875)
    extrude(amount=-0.5, mode=Mode.SUBTRACT) # Body 1 FINISHEED
# rebuilt slot
    with BuildSketch(Plane.XY.offset(2.24)) as sk:
        with BuildLine():
            RadiusArc((-1.625, 3.5), (-1.625, 4.5), radius=-0.5)
            Line((-1.625, 4.5), (-2.375, 4.5))
            RadiusArc((-2.375, 4.5), (-2.375, 3.5), radius=-0.5)
            Line((-2.375, 3.5), (-1.625, 3.5))  # closing line
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=-0.5)
# pin 
    with BuildSketch(Plane.XY.offset(-0.25)) as sk:
        with BuildLine():
            Line((-0.6682, -4.5), (0.6682, -4.5))
            Line((0.6682, -4.5), (0.6682, -5.48))
            RadiusArc((0.6682, -5.48), (0.6482, -5.5), radius=0.02)
            Line((0.6482, -5.5), (0.645, -5.5))
            RadiusArc((0.645, -5.5), (0.625, -5.52), radius=-0.02)
            Line((0.625, -5.52), (0.6191, -7.9059))
            Line((0.6191, -7.9059), (0.375, -8.1583))   # straight line instead of arc
            Line((0.375, -8.1583), (0.375, -16.5166))
            RadiusArc((0.375, -16.5166), (0.3746, -16.5208), radius=0.02)
            Line((0.3746, -16.5208), (0.2218, -17.2342))
            RadiusArc((0.2218, -17.2342), (0.2022, -17.25), radius=0.02)
            Line((0.2022, -17.25), (-0.2022, -17.25))
            RadiusArc((-0.2022, -17.25), (-0.2218, -17.2342), radius=0.02)
            Line((-0.2218, -17.2342), (-0.3746, -16.5208))
            RadiusArc((-0.3746, -16.5208), (-0.375, -16.5166), radius=0.02)
            Line((-0.375, -16.5166), (-0.375, -8.1583))
            Line((-0.375, -8.1583), (-0.6191, -7.9059))  # straight line instead of arc
            Line((-0.6191, -7.9059), (-0.625, -5.52))
            RadiusArc((-0.625, -5.52), (-0.645, -5.5), radius=-0.02)
            Line((-0.645, -5.5), (-0.6482, -5.5))
            RadiusArc((-0.6482, -5.5), (-0.6682, -5.48), radius=0.02)
            Line((-0.6682, -5.48), (-0.6682, -4.5))# closing line
        make_face()

        with BuildLine():
            Line((1.8718, -4.5), (3.2082, -4.5))
            Line((3.2082, -4.5), (3.2082, -5.48))
            RadiusArc((3.2082, -5.48), (3.1882, -5.5), radius=0.02)
            Line((3.1882, -5.5), (3.185, -5.5))
            RadiusArc((3.185, -5.5), (3.165, -5.52), radius=-0.02)
            Line((3.165, -5.52), (3.1591, -7.9059))
            Line((3.1591, -7.9059), (2.915, -8.1583))
            Line((2.915, -8.1583), (2.915, -16.5166))
            RadiusArc((2.915, -16.5166), (2.9146, -16.5208), radius=0.02)
            Line((2.9146, -16.5208), (2.7618, -17.2342))
            RadiusArc((2.7618, -17.2342), (2.7422, -17.25), radius=0.02)
            Line((2.7422, -17.25), (2.3378, -17.25))
            RadiusArc((2.3378, -17.25), (2.3182, -17.2342), radius=0.02)
            Line((2.3182, -17.2342), (2.1654, -16.5208))
            RadiusArc((2.1654, -16.5208), (2.165, -16.5166), radius=0.02)
            Line((2.165, -16.5166), (2.165, -8.1583))
            Line((2.165, -8.1583), (1.9209, -7.9059))
            Line((1.9209, -7.9059), (1.915, -5.52))
            RadiusArc((1.915, -5.52), (1.895, -5.5), radius=-0.02)
            Line((1.895, -5.5), (1.8718, -5.5))
            RadiusArc((1.8718, -5.5), (1.8518, -5.48), radius=0.02)
            Line((1.8518, -5.48), (1.8718, -4.5))

        make_face()

        with BuildLine():
                Line((-3.2082, -4.5), (-1.8718, -4.5))
                Line((-1.8718, -4.5), (-1.8718, -5.48))
                RadiusArc((-1.8718, -5.48), (-1.8918, -5.5), radius=0.02)
                Line((-1.8918, -5.5), (-1.895, -5.5))
                RadiusArc((-1.895, -5.5), (-1.915, -5.52), radius=-0.02)
                Line((-1.915, -5.52), (-1.9209, -7.9059))
                Line((-1.9209, -7.9059), (-2.165, -8.1583))
                Line((-2.165, -8.1583), (-2.165, -16.5166))
                RadiusArc((-2.165, -16.5166), (-2.1654, -16.5208), radius=0.02)
                Line((-2.1654, -16.5208), (-2.3182, -17.2342))
                RadiusArc((-2.3182, -17.2342), (-2.3378, -17.25), radius=0.02)
                Line((-2.3378, -17.25), (-2.7422, -17.25))
                RadiusArc((-2.7422, -17.25), (-2.7618, -17.2342), radius=0.02)
                Line((-2.7618, -17.2342), (-2.9146, -16.5208))
                RadiusArc((-2.9146, -16.5208), (-2.915, -16.5166), radius=0.02)
                Line((-2.915, -16.5166), (-2.915, -8.1583))
                Line((-2.915, -8.1583), (-3.1591, -7.9059))
                Line((-3.1591, -7.9059), (-3.165, -5.52))
                RadiusArc((-3.165, -5.52), (-3.185, -5.5), radius=-0.02)
                Line((-3.185, -5.5), (-3.1882, -5.5))
                RadiusArc((-3.1882, -5.5), (-3.2082, -5.48), radius=0.02)
                Line((-3.2082, -5.48), (-3.2082, -4.5))
        make_face()
    extrude(amount=-0.5)

    min_z = part.faces().sort_by(Axis.Z)[0].center().Z
    bottom_faces = ShapeList([
        f for f in part.faces()
        if abs(f.center().Z - min_z) < 0.05
    ])
    bottom_edges = ShapeList([e for f in bottom_faces for e in f.edges()])
    y_edges = bottom_edges.filter_by(Axis.Y)
    fillet(y_edges, radius=0.4)



show(part)

# show(part, alphas=[0.5])
export_stl(part.part, '527_generated.stl')