# 544
from build123d import *
from ocp_vscode import show

with BuildPart() as part:
    with BuildSketch(Plane.XZ.offset(-7.62)) as sk:
        with BuildLine():
            Polyline(
                ( 4.445, -0.06),
                ( 4.445,  1.66),
                (-9.555,  1.66),
                (-9.555, -0.06),
                close=True
            )
        make_face()
    extrude(amount=15.2)
    # cut
    with BuildSketch(Plane.XZ.offset(-7.62)) as sk:
        with BuildLine():
            Polyline(
            (-9.355, 0.14),
            (-9.355, 1.46),
            ( 4.245, 1.46),
            ( 4.245, 0.14),
                close=True
            )
        make_face()
    extrude(amount=15.2, mode= Mode.SUBTRACT)

    # left cut
    with BuildSketch(Plane.XY.offset(1.66)) as sk:
        with BuildLine():
            Polyline(
                (-7.3043, 7.7),
                (-5.848,  4.7827),
                ( 2.301,  4.7827),
                ( 3.176,  6.6764),
                ( 4.445,  6.6764),
                ( 4.445,  7.7),
                close=True
            )
        make_face()
    extrude(amount=-0.2, mode= Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(-0.06)) as sk:
        with BuildLine():
            Polyline(
                (-5.4302, 6.6764),
                (-5.4302, 7.7),
                ( 4.445,  7.7),
                ( 4.445,  6.6764),
                close=True
            )
        make_face()
    extrude(amount=1.7, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(-0.06)) as sk:
        with BuildLine():
            Polyline(
                ( 3.7488,  5.6409),
                ( 3.7488,  2.0494),
                (-3.1925,  2.0494),
                (-3.1925,  1.8494),
                (-3.9265,  1.8494),
                (-3.9265,  2.0494),
                (-5.4302,  2.0494),
                (-5.4302,  5.6409),
                close=True
            )
        make_face()
    extrude(amount=0.2, mode= Mode.SUBTRACT)

# window left 
    with BuildSketch(Plane.XY.offset(1.66)) as sk:
        with BuildLine():
            RadiusArc((-4.746,  0.6159), (-5.006,  0.8763), radius=0.26)
            Line((-5.006,  0.8763), (-5.0022, 3.7386))
            RadiusArc((-5.0022, 3.7386), (-4.7795, 3.9527), radius=0.2605)
            Line((-4.7795, 3.9527), (-3.4613, 3.9549))
            RadiusArc((-3.4613, 3.9549), (-3.2009, 3.6948), radius=0.2602)
            Line((-3.2009, 3.6948), (-3.2009, 1.3259))
            RadiusArc((-3.2009, 1.3259), (-2.8009, 1.3259), radius=-0.2)
            Line((-2.8009, 1.3259), (-2.8009, 3.6945))
            RadiusArc((-2.8009, 3.6945), (-2.5405, 3.9549), radius=0.2604)
            Line((-2.5405, 3.9549), (-1.2563, 3.9549))
            RadiusArc((-1.2563, 3.9549), (-0.9959, 3.6945), radius=0.2604)
            Line((-0.9959, 3.6945), (-0.9959, 0.8763))
            RadiusArc((-0.9959, 0.8763), (-1.2563, 0.6159), radius=0.2604)
            Line((-1.2563, 0.6159), (-4.746,  0.6159))  # closing line
        make_face()
    extrude(amount=-0.2, mode=Mode.SUBTRACT)

# Window right 
    with BuildSketch(Plane.XY.offset(1.66)) as sk:
        with BuildLine():
            RadiusArc((-0.1039, 0.6181), (-0.3266, 0.8321), radius=0.2605)
            Line((-0.3266, 0.8321), (-0.3304, 3.6943))
            RadiusArc((-0.3304, 3.6943), (-0.0699, 3.9549), radius=0.2603)
            Line((-0.0699, 3.9549), ( 1.2483, 3.9527))
            RadiusArc(( 1.2483, 3.9527), ( 1.4709, 3.7386), radius=0.2604)
            Line(( 1.4709, 3.7386), ( 1.4748, 1.3259))
            RadiusArc(( 1.4748, 1.3259), ( 1.8747, 1.3262), radius=-0.2)
            Line(( 1.8747, 1.3262), ( 1.8747, 3.6945))
            RadiusArc(( 1.8747, 3.6945), ( 2.1351, 3.9549), radius=0.2604)
            Line(( 2.1351, 3.9549), ( 3.4193, 3.9549))
            RadiusArc(( 3.4193, 3.9549), ( 3.6797, 3.6945), radius=0.2604)
            Line(( 3.6797, 3.6945), ( 3.6797, 0.8762))
            RadiusArc(( 3.6797, 0.8762), ( 3.4193, 0.6159), radius=0.2603)
            Line(( 3.4193, 0.6159), (-0.1039, 0.6181))  # closing line
        make_face()
    extrude(amount=-0.2, mode=Mode.SUBTRACT)
# 
    with BuildSketch(Plane.XY.offset(-0.06)) as sk:
        # rectangle 1
        with BuildLine():
            Polyline(
                ( 1.9195, 7.033),
                ( 2.6825, 7.033),
                ( 2.6825, 5.2843),
                ( 1.9195, 5.2843),
                close=True
            )
        make_face()
        # rectangle 2
        with BuildLine():
            Polyline(
                (-3.4043, 7.033),
                (-3.4043, 5.2843),
                (-4.1673, 5.2843),
                (-4.1673, 7.033),
                close=True
            )
        make_face()
    extrude(amount=0.1)
# bottom notch 
    with BuildSketch(Plane.XY.offset(-0.06)) as sk:
        # rectangle 1
        with BuildLine():
            Polyline(
                ( 3.3159, -7.62),
                ( 3.3159, -6.6106),
                ( 1.449,  -6.6106),
                ( 1.449,  -7.62),
                close=True
            )
        make_face()
        # rectangle 2
        with BuildLine():
            Polyline(
                (-2.4275, -7.62),
                (-2.4275, -6.6106),
                (-4.2945, -6.6106),
                (-4.2945, -7.62),
                close=True
            )
        make_face()
    extrude(amount=0.2, mode= Mode.SUBTRACT)

# bottom chips
    with BuildSketch(Plane.XY.offset(-0.06)) as sk:
        # rectangle 1
        with BuildLine():
            Polyline(
                ( 3.0344, -7.8683),
                ( 3.0344, -6.9763),
                ( 1.7494, -6.9763),
                ( 1.7494, -7.8683),
                close=True
            )
        make_face()
        # rectangle 2
        with BuildLine():
            Polyline(
                (-2.7199, -7.8683),
                (-2.7199, -6.9763),
                (-4.0049, -6.9763),
                (-4.0049, -7.8683),
                close=True
            )
        make_face()
    extrude(amount=0.1)
# pins 
#1
    with BuildSketch(Plane.YZ.offset(3.4162)) as sk:
        with BuildLine():
            Polyline(
                ( 3.8054,  0.04),
                ( 3.8054, -0.06),
                ( 2.3054, -0.06),
                ( 2.3054,  0.24),
                (-4.6946,  0.24),
                (-4.6946,  0.34),
                ( 2.4054,  0.34),
                ( 2.4054,  0.04),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
#2
    with BuildSketch(Plane.YZ.offset(2.316)) as sk:
        with BuildLine():
            Polyline(
                ( 3.8054,  0.04),
                ( 3.8054, -0.06),
                ( 2.3054, -0.06),
                ( 2.3054,  0.24),
                (-4.6946,  0.24),
                (-4.6946,  0.34),
                ( 2.4054,  0.34),
                ( 2.4054,  0.04),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
    #3
    with BuildSketch(Plane.YZ.offset(0.116)) as sk:
        with BuildLine():
            Polyline(
                ( 3.8054,  0.04),
                ( 3.8054, -0.06),
                ( 2.3054, -0.06),
                ( 2.3054,  0.24),
                (-4.6946,  0.24),
                (-4.6946,  0.34),
                ( 2.4054,  0.34),
                ( 2.4054,  0.04),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
    #4
    with BuildSketch(Plane.YZ.offset(-2.084)) as sk:
        with BuildLine():
            Polyline(
                ( 3.8054,  0.04),
                ( 3.8054, -0.06),
                ( 2.3054, -0.06),
                ( 2.3054,  0.24),
                (-4.6946,  0.24),
                (-4.6946,  0.34),
                ( 2.4054,  0.34),
                ( 2.4054,  0.04),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
# 5 , 1
    with BuildSketch(Plane.YZ.offset(1.2162)) as sk:
        with BuildLine():
            Polyline(
                ( 4.0054, -0.06),
                ( 4.0054,  0.04),
                ( 2.6054,  0.04),
                ( 2.6054,  0.34),
                (-4.4946,  0.34),
                (-4.4946,  0.24),
                ( 2.5054,  0.24),
                ( 2.5054, -0.06),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
#6,2
    with BuildSketch(Plane.YZ.offset(-0.984)) as sk:
        with BuildLine():
            Polyline(
                ( 4.0054, -0.06),
                ( 4.0054,  0.04),
                ( 2.6054,  0.04),
                ( 2.6054,  0.34),
                (-4.4946,  0.34),
                (-4.4946,  0.24),
                ( 2.5054,  0.24),
                ( 2.5054, -0.06),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
#7,3
    with BuildSketch(Plane.YZ.offset(-4.284)) as sk:
        with BuildLine():
            Polyline(
                ( 4.0054, -0.06),
                ( 4.0054,  0.04),
                ( 2.6054,  0.04),
                ( 2.6054,  0.34),
                (-4.4946,  0.34),
                (-4.4946,  0.24),
                ( 2.5054,  0.24),
                ( 2.5054, -0.06),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
# last lower pin
    with BuildSketch(Plane.YZ.offset(-3.1838)) as sk:
        with BuildLine():
            Polyline(
                ( 3.4054, -0.06),
                ( 3.4054,  0.04),
                ( 2.0054,  0.04),
                ( 2.0054,  0.34),
                (-5.0946,  0.34),
                (-5.0946,  0.24),
                ( 1.9054,  0.24),
                ( 1.9054, -0.06),
                close=True
            )
        make_face()
    extrude(amount=-0.5)
# back plate 
    with BuildSketch(Plane.XY.offset(-1.66)) as sk:
        with BuildLine():
            Polyline(
                (-10.795,  10.16),
                ( 10.795,  10.16),
                ( 10.795, -10.16),
                (-10.795, -10.16),
                close=True
            )
        make_face()
    extrude(amount=1.6)
# 1st holes
    with BuildSketch(Plane.XY.offset(-1.66)) as sk:
        with Locations(
            (9.525,  7.62),
            (9.525,  5.08),
            (9.525,  2.54),
            (9.525,  0.0),
            (9.525, -2.54),
            (9.525, -5.08),
            (9.525, -7.62),
        ):
            Circle(0.508)
    extrude(amount=1.6, mode=Mode.SUBTRACT)
# tiny hole 
    with BuildSketch(Plane.XY.offset(-1.66)) as sk:
        with Locations((3.175, -5.08)):
            Circle(0.254)
    extrude(amount=1.6, mode=Mode.SUBTRACT)

show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  

export_stl(part.part, '544_generated.stl')