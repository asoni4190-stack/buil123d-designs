# # from build123d import *
# # from ocp_vscode import show

# # with BuildPart() as part:

# #     with BuildSketch():
# #         RegularPolygon(
# #             radius=10,
# #             side_count=8,
# #             rotation=22.5
# #         )

# #     extrude(amount=5)

# # show(part)


# from build123d import *
# from ocp_vscode import show







##Ye wala coding method use krna h




from build123d import *
from ocp_vscode import show

with BuildPart() as part:

    with BuildSketch():
        Polygon(
        (0.0, 0.0),
        (-28.1387, 0.000),
        (-47.2648, 18.9758),
        (-47.2648, 51.520),
        (-22.2468, 76.1568),
        (22.3412, 76.1568),
        (47.2648, 51.5597),
        (47.2648, 18.9758),
        (28.1264, 0.000),
        (47.2648, -19.2359),
        (47.2648, -51.8225),
        (22.3383, -76.6368),
        (-22.2472, -76.6368),
        (-47.2648, -51.802),
        (-47.2648, -19.2359),
        (-28.1387, 0.000)
            )
    extrude(amount=1)

    # # Get the top face
    # top_face = part.faces().sort_by(Axis.Z)[-1]

    # # Draw outer and inner polygons on top face to create a 1mm thick wall
    with BuildSketch(Plane.XY.offset(1)):
        outer = Polygon(
        (0.0, 0.0),
        (-28.1387, 0.000),
        (-47.2648, 18.9758),
        (-47.2648, 51.520),
        (-22.2468, 76.1568),
        (22.3412, 76.1568),
        (47.2648, 51.5597),
        (47.2648, 18.9758),
        (28.1264, 0.000),
        (47.2648, -19.2359),
        (47.2648, -51.8225),
        (22.3383, -76.6368),
        (-22.2472, -76.6368),
        (-47.2648, -51.802),
        (-47.2648, -19.2359),
        (-28.1387, 0.000)
            )
#inner sketch of outer wall
        inner = Polygon(
        (0.0, 0.0),
        (-28.1387, 0.000),
        (-47.2648, 18.9758),
        (-47.2648, 51.520),
        (-22.2468, 76.1568),
        (22.3412, 76.1568),
        (47.2648, 51.5597),
        (47.2648, 18.9758),
        (28.1264, 0.000),
        (47.2648, -19.2359),
        (47.2648, -51.8225),
        (22.3383, -76.6368),
        (-22.2472, -76.6368),
        (-47.2648, -51.802),
        (-47.2648, -19.2359),
        (-28.1387, 0.000)
            )
    #         # align=None,
    #     )
        offset(amount=-1, mode=Mode.SUBTRACT)

    extrude(amount=4)

#inner part cut
    # with BuildSketch(Plane.XY):
    #     Polygon(
    #         (-22.2642, 5.8682),
    #         (-35.5292, 18.9758),
    #         (-35.5292, 51.5335),
    #         (-22.2642, 64.4213),
    #         (22.3676, 64.4213),
    #         (35.5292, 51.5335),
    #         (35.5292, 18.9758),
    #         (22.3676, 5.8682),
    #     )
    # # extrude(amount=1, mode=Mode.SUBTRACT)
    p1 = (-22.2642, 5.8682)
    p2 = (-35.5292, 18.9758)
    p3 = (-35.5292, 51.5335)
    p4 = (-22.2642, 64.4213)
    p5 = (22.3676, 64.4213)
    p6 = (35.5292, 51.5335)
    p7 = (35.5292, 18.9758)
    p8 = (22.3676, 5.8682)
    l1 = (-22.2642, -5.8682)
    l2 = (-35.5292, -18.9758)
    l3 = (-35.5292, -51.5335)
    l4 = (-22.2642, -64.4213)
    l5 = (22.3676, -64.4213)
    l6 = (35.5292, -51.5335)
    l7 = (35.5292, -18.9758)
    l8 = (22.3676, -5.8682)
    with BuildSketch(Plane.XY) as inr:
        with BuildLine() as bl:
            Line(p1, p2)
            Line(p2, p3)
            Line(p3, p4)
            Line(p4, p5)
            Line(p5, p6)
            Line(p6, p7)
            Line(p7, p8)
            Line(p8, p1)

        make_face()  # ← must be OUTSIDE BuildLine but INSIDE BuildSketch
    with BuildSketch(Plane.XY) as inrl:
        with BuildLine() as bll:
            Line(l1, l2)
            Line(l2, l3)
            Line(l3, l4)
            Line(l4, l5)
            Line(l5, l6)
            Line(l6, l7)
            Line(l7, l8)
            Line(l8, l1)
        
        make_face()  # ← must be OUTSIDE BuildLine but INSIDE BuildSketch
    extrude(amount=1, mode=Mode.SUBTRACT)

    # mirror(about=Plane.XZ)

    with BuildSketch(Plane.XY.offset(1))as inrwll:
        with BuildLine() as bl:
            Line(p1, p2)
            Line(p2, p3)
            Line(p3, p4)
            Line(p4, p5)
            Line(p5, p6)
            Line(p6, p7)
            Line(p7, p8)
            Line(p8, p1)
    
        make_face()
        offset(amount=-1, mode=Mode.SUBTRACT)
    extrude(amount=4)

    with BuildSketch(Plane.XY.offset(1))as inrwall:       
        with BuildLine() as bl:
            Line(l1, l2)
            Line(l2, l3)
            Line(l3, l4)
            Line(l4, l5)
            Line(l5, l6)
            Line(l6, l7)
            Line(l7, l8)
            Line(l8, l1)
        make_face()
        offset(amount=-1, mode=Mode.SUBTRACT)
    extrude(amount=4)
       
    a= 22.264
    b= 41.397
    c= 18.967
    d= 51.537
    e= 70.289
    o=0 
    
    with BuildSketch(Plane.XY)as hole:       
        with Locations((-a,e),(a,e),(-b,d),(b,d),(-b,c),(b,c),(-a,o),(a,o),(-b,-c),(b,-c),(-b,-d),(b,-d),(-a,-e),(a,-e)):
            Circle(1.5)
    extrude(amount=1,  mode=Mode.SUBTRACT)

show(part)

vol = part.part.volume

print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part , "/Users/softage/Downloads/Digital Clock/segment_bottom.stl")