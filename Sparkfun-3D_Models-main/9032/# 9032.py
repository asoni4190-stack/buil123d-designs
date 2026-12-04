# 9032 Products 
# Door Knob


from build123d import *
from ocp_vscode import show

offset = 0.1286

with BuildPart() as part:
    with BuildSketch(Plane.XZ) as sk:
        with BuildLine():
            Line((0.0,              -0.9525),  (0.1321,          17.3355))
            RadiusArc((0.1321,      17.3355),  (6.4922,  16.2181), radius=18.9872)
            RadiusArc((6.4922,      16.2181),  (8.5286,  15.1),    radius=9.0906)
            RadiusArc((8.5286,      15.1),     (9.6251,  13.9701), radius=4.2633)
            RadiusArc((9.6251,      13.9701),  (10.0265, 12.8905), radius=2.5459)
            Line((10.0265, 12.8905), (5.687,   11.6205))
            Line((5.687,   11.6205), (5.695,    6.7945))
            RadiusArc((5.695,        6.7945),  (11.132,   4.4426), radius=7.9846)
            RadiusArc((11.132,       4.4426),  (13.460,  -1.4605), radius=13.3321)
            Line((13.460,  -1.4605), (12.9498, -1.4605))
            RadiusArc((12.9498,     -1.4605),  (10.2183,  4.6438), radius=-10.1993)
            RadiusArc((10.2183,      4.6438),  (5.1927,   6.3349), radius=-8.9901)
            Line((5.1927,   6.3349), (3.2212,   2.2882))
            Line((3.2212,   2.2882), (3.2324,  -0.9525))
            Line((3.2324,  -0.9525), (0.0,     -0.9525))
        make_face()
    revolve(axis=Axis.Z, revolution_arc=360)
    


    with BuildSketch(Plane.XY.offset(-1)) as sk:
        Rectangle(15.875,15.875)
    extrude(amount=-12)

    with BuildSketch(Plane.XY.offset(-13)) as sk:
        with BuildLine():
            Polyline(
                ( 7.9375,  3.5843),
                ( 7.9375, -4.5437),
                ( 9.465, -4.5437),
                ( 9.465,  3.5843),
                close=True
            )
        make_face()
    extrude(amount=5.334)

    with BuildSketch(Plane.XY.offset(-13)) as sk:
        with BuildLine():
            Polyline(
                (-5.4575, 13.8078),
                (-5.4575, 7.9375),
                ( 5.4645,  7.9375),
                ( 5.4645, 13.8078),
                close=True
            )
        make_face()
    extrude(amount=2.413)


    with BuildSketch(Plane.XY.offset(-10.587)) as sk:
        with BuildLine():
            Polyline(
                (-3.0445,  7.4578),
                (-3.0445, 12.7918),
                ( 3.0515, 12.7918),
                ( 3.0515,  7.4578),
                close=True
            )
        make_face()
    extrude(amount=2.286)

    with BuildSketch(Plane.XY.offset(-8.301)) as sk:
        with Locations((0.0, 10.1248)):
            Circle(1.4)
    extrude(amount=1.778)

    with BuildSketch(Plane.XZ.offset(-12.2555)) as sk:
        with Locations((0.0,-4.8003 )):
            Circle(1.4)
    extrude(amount=4.318)

# one of the air vent

    with BuildSketch(Plane.YZ.offset(-7.9375)) as sk:
        with BuildLine():
            Polyline(
                (-5.3692, -12.5),
                (-5.3692,  -0.9525),
                ( 4.4098,  -0.9525),
                ( 4.4098, -12.5),
                close=True
            )
        make_face()
    extrude(amount=-3.175)
#1
    with BuildSketch(Plane.YZ.offset(-11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(4.5)  # radius = dia/2 = 9/2
    extrude(amount=0.508, mode= Mode.SUBTRACT)
#2
    with BuildSketch(Plane.YZ.offset(-11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(3)  # radius = dia/2 = 9/2
    extrude(amount=0.508)
#2 Rectangle
    with BuildSketch(Plane.YZ.offset(-11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Rectangle(9.5,1.557)  # radius = dia/2 = 9/2
    extrude(amount=0.508)
# + rectangle
    with BuildSketch(Plane.YZ.offset(-11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Rectangle(1.557,9.5)  # radius = dia/2 = 9/2
    extrude(amount=0.508)
# inner 
    with BuildSketch(Plane.YZ.offset(-11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(2.41)  # radius = dia/2 = 9/2
    extrude(amount=0.508, mode= Mode.SUBTRACT)
#final
    with BuildSketch(Plane.YZ.offset(-11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(1.8415)  # radius = dia/2 = 9/2
    extrude(amount=0.508)

# ZX plane

    with BuildSketch(Plane.XZ.offset(7.9375)) as sk:
        with BuildLine():
            Polyline(
                (-5.3692, -12.5),
                (-5.3692,  -0.9525),
                ( 4.4098,  -0.9525),
                ( 4.4098, -12.5),
                close=True
            )
        make_face()
    extrude(amount=3.175)
# #1
    with BuildSketch(Plane.XZ.offset(11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(4.5)  # radius = dia/2 = 9/2
    extrude(amount=-0.508, mode= Mode.SUBTRACT)
# # # #2
    with BuildSketch(Plane.XZ.offset(11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(3)  # radius = dia/2 = 9/2
    extrude(amount=-0.508)
# # #2 Rectangle
    with BuildSketch(Plane.XZ.offset(11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Rectangle(9.5,1.557)  # radius = dia/2 = 9/2
    extrude(amount=-0.508)
# # + rectangle
    with BuildSketch(Plane.XZ.offset(11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Rectangle(1.557,9.5)  # radius = dia/2 = 9/2
    extrude(amount=-0.508)
# # inner 
    with BuildSketch(Plane.XZ.offset(11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(2.41)  # radius = dia/2 = 9/2
    extrude(amount=-0.508, mode= Mode.SUBTRACT)
# # #final
    with BuildSketch(Plane.XZ.offset(11.1125)) as sk:
        with Locations((-0.4797, -6.5)):
            Circle(1.8415)  # radius = dia/2 = 9/2
    extrude(amount=-0.508)
# Pins
    with BuildSketch(Plane.XY.offset(-12.5)) as pin1:
        with BuildLine():
            Polyline(
                (-9.7755, -2.6387),
                (-9.7755, -3.4007),
                (-9.2675, -3.4007),
                (-9.2675, -2.6387),
                close=True
            )
        make_face()
    extrude(amount=-4.8)
    # chamfer(part.faces().sort_by(Axis.Z)[0].edges(), length=0.1, length2=0.6) 
    # x_edges = part.faces().sort_by(Axis.Z)[0].edges().filter_by(Axis.X)
    # chamfer(x_edges, length=0.38) 
# 
    with BuildSketch(Plane.XY.offset(-12.5)) as pin2:
        with BuildLine():
            Polyline(
                (-9.7755, -0.0987),
                (-9.7755, -0.8607),
                (-9.2675, -0.8607),
                (-9.2675, -0.0987),
                close=True
            )
        make_face()
    extrude(amount=-4.8)
    # x_edges = part.faces().sort_by(Axis.Z)[0].edges().filter_by(Axis.X)
    # chamfer(x_edges, length=0.38)
  
    with BuildSketch(Plane.XY.offset(-12.5)) as pin3:
        with BuildLine():
            Polyline(
                (-9.7755,  2.4413),
                (-9.7755,  1.6793),
                (-9.2675,  1.6793),
                (-9.2675,  2.4413),
                close=True
            )
        make_face()
    extrude(amount=-4.8)

### vert
    # with BuildSketch(Plane.XY.offset(-12.5)) as pin1:
    #         with BuildLine():
    #             Polyline(
    #                 (2.6387,  -9.7755),
    #                 (3.4007,  -9.7755),
    #                 (3.4007,  -9.2675),
    #                 (2.6387,  -9.2675),
    #                 close=True
    #             )
    #         make_face()
    # extrude(amount=-4.8)
    min_z = part.faces().sort_by(Axis.Z)[0].center().Z
    bottom_faces = ShapeList([
        f for f in part.faces()
        if abs(f.center().Z - min_z) < 0.05
    ])
    bottom_edges = ShapeList([e for f in bottom_faces for e in f.edges()])
    x_edges = bottom_edges.filter_by(Axis.X)
    chamfer(x_edges, length=0.38)
    # with BuildSketch(Plane.XY.offset(-12.5)) as pin2:
    #     with BuildLine():
    #         Polyline(
    #             ( -0.0987,-9.7755),
    #             (-0.8607,-9.7755 ),
    #             (-0.8607,-9.2675 ),
    #             ( -0.0987,-9.2675),
    #             close=True
    #         )
    #     make_face()
    # extrude(amount=-4.8)
    # rectangle 1
    # rectangle 1
    with BuildSketch(Plane.XY.offset(-12.3825)) as pin_a:
        with BuildLine():
            Polyline(
                (-2.9175, -9.7587),
                (-2.9175, -9.2507),
                (-2.1555, -9.2507),
                (-2.1555, -9.7587),
                close=True
            )
        make_face()
    extrude(amount=-4.8)

    # rectangle 2
    with BuildSketch(Plane.XY.offset(-12.3825)) as pin_b:
        with BuildLine():
            Polyline(
                (-0.3775, -9.2507),
                (-0.3775, -9.7587),
                ( 0.3845, -9.7587),
                ( 0.3845, -9.2507),
                close=True
            )
        make_face()
    extrude(amount=-4.8)

    # rectangle 3
    with BuildSketch(Plane.XY.offset(-12.3825)) as pin_c:
        with BuildLine():
            Polyline(
                ( 2.1625, -9.2507),
                ( 2.1625, -9.7587),
                ( 2.9245, -9.7587),
                ( 2.9245, -9.2507),
                close=True
            )
        make_face()
    extrude(amount=-4.8)
    min_z = part.faces().sort_by(Axis.Z)[4].center().Z
    bottom_faces = ShapeList([
        f for f in part.faces()
        if abs(f.center().Z - min_z) < 0.05
    ])
    bottom_edges = ShapeList([e for f in bottom_faces for e in f.edges()])
    y_edges = bottom_edges.filter_by(Axis.Y)
    chamfer(y_edges, length=0.38)
# small pins
    # rectangle 1
    with BuildSketch(Plane.XY.offset(-13)) as sk:
        with BuildLine():
            Polyline(
                (-3.6795, 12.2838),
                (-3.6795, 11.7758),
                (-3.4255, 11.7758),
                (-3.4255, 12.2838),
                close=True
            )
        make_face()
        # rectangle 2
        with BuildLine():
            Polyline(
                (-3.6795, 7.9658),
                (-3.6795, 7.4578),
                (-3.4255, 7.4578),
                (-3.4255, 7.9658),
                close=True
            )
        make_face()
        mirror(about=Plane.ZY)

    extrude(amount=-2.54)

# ede at a perticular plane along X axis
    target_z = -15.54  # your specific plane offset value
    target_faces = ShapeList([
        f for f in part.faces()
        if abs(f.center().Z - target_z) < 0.05
    ])
    target_edges = ShapeList([e for f in target_faces for e in f.edges()])
    y_edges = target_edges.filter_by(Axis.X)
    chamfer(y_edges, length=0.253)

# fileet pillar
    with BuildSketch(Plane.XY.offset(-13)) as sk:
        with Locations (( 15.875/2 - 0.25 ,15.875/2 - 0.5), (- 15.875/2 + 0.25 ,15.875/2 - 0.5),(- 15.875/2 + 0.25 ,-15.875/2 + 0.5), ( 15.875/2 - 0.25 ,-15.875/2 + 0.5)):
            Rectangle(0.5,1)
    extrude(amount=-4.44)

    target_z = -17.44  # your specific plane offset value
    target_faces = ShapeList([
        f for f in part.faces()
        if abs(f.center().Z - target_z) < 0.05
    ])
    target_edges = ShapeList([e for f in target_faces for e in f.edges()])
    y_edges = target_edges.filter_by(Axis.X)
    fillet(y_edges, radius=0.49999)

show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")
export_stl(part.part, '9032_generated.stl')