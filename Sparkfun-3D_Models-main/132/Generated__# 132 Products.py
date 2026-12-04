# 132 Products
from build123d import*
from ocp_vscode import show
offzy= 6.642
with BuildPart() as part:


    # points = [
    # (6.6421, 3.81, 0.0),
    # (6.6421, 16.383, 0.0),
    # (6.6421, 16.383, 12.5787),
    # ('R', 2.3368, 6.6421, 15.2146, 14.6025),  
    # (6.6421, 9.271, 18.034),
    # (6.6421, 4.318, 18.034),
    # (6.6421, 4.318, 5.461),
    # (6.6421, 3.81, 4.5811),]

    with BuildSketch(Plane.YZ.offset(-offzy)) as side:
        with BuildLine() as fixing:

            Line((3.81, 0.0), (16.383, 0.0))
            # Line 2: (16.383, 0.0) → (16.383, 12.5787)
            Line((16.383, 0.0), (16.383, 12.5787))
            # Arc: R=2.3368 | start=(16.383, 12.5787) → end=(15.2146, 14.6025)
            RadiusArc((16.383, 12.5787), (15.2146, 14.6025), radius=-2.3368)
            # Line 3: (15.2146, 14.6025) → (9.271, 18.034)
            Line((15.2146, 14.6025), (9.271, 18.034))
            # Line 4: (9.271, 18.034) → (4.318, 18.034)
            Line((9.271, 18.034), (4.318, 18.034))
            # Line 5: (4.318, 18.034) → (4.318, 5.461)
            Line((4.318, 5.461), (4.318, 18.034))
            # Line 6: (4.318, 5.461) → (3.81, 4.5811)
            Line((4.318, 5.461), (3.81, 4.5811))
            # Closing line: (3.81, 4.5811) → (3.81, 0.0)
            Line((3.81, 4.5811), (3.81, 0.0))
        make_face()
    extrude(amount=offzy*2)

#     points = [
#     (4.9403, 9.2964, 0.0),
#     (5.334, 9.2964, 0.0),
#     (5.334, 12.0904, 0.0),
#     (4.9403, 12.0904, 0.0),
# ]
    with BuildSketch() as box1:
        with BuildLine() as boxfirst2:
            # Rectangle from points
            Line((4.9403, 9.2964), (5.334,  9.2964))   # bottom
            Line((5.334,  9.2964), (5.334,  12.0904))  # right
            Line((5.334, 12.0904), (4.9403, 12.0904))  # top
            Line((4.9403, 12.0904),(4.9403,  9.2964))  # left
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=9.677, mode=Mode.SUBTRACT)

#2nd box 
    # points = [
    # (-4.9403, 14.097, 0.0),
    # (4.9403, 14.097, 0.0),
    # (4.9403, 7.2644, 0.0),
    # (3.3465, 7.2644, 0.0),
    # (3.3465, 5.588, 0.0),
    # (-3.3465, 5.588, 0.0),
    # (-3.3465, 7.2644, 0.0),
    # (-4.9403, 7.2644, 0.0),]

    with BuildSketch() as box2:
        with BuildLine() as boxsec:

            Line((-4.9403, 14.097),  (4.9403,  14.097))   # top
            Line((4.9403,  14.097),  (4.9403,   7.2644))  # right outer drop
            Line((4.9403,   7.2644), (3.3465,   7.2644))  # right step in
            Line((3.3465,   7.2644), (3.3465,   5.588))   # right inner drop
            Line((3.3465,   5.588),  (-3.3465,  5.588))   # bottom inner
            Line((-3.3465,  5.588),  (-3.3465,  7.2644))  # left inner rise
            Line((-3.3465,  7.2644), (-4.9403,  7.2644))  # left step out
            Line((-4.9403,  7.2644), (-4.9403,  14.097))  # left outer rise

        make_face()
    extrude(amount=12.776, mode=Mode.SUBTRACT)
#third top
    with BuildSketch() as box3:
        with BuildLine() as boxthird:
            Line((-3.3274, 15.748), (3.3274,  15.748))   # top
            Line((3.3274,  15.748), (3.3274,  14.097))   # right
            Line((3.3274,  14.097), (-3.3274, 14.097))   # bottom
            Line((-3.3274, 14.097), (-3.3274, 15.748))   # left
        make_face()
    extrude(amount=3.327, mode= Mode.SUBTRACT)

# wall for pin
    with BuildSketch(Plane.XY.offset(12.776)) as box4:
        with BuildLine() as boxfourth:
            Line((3.3274,  9.4234), (3.3274,  14.097))   # right
            Line((3.3274,  14.097), (-3.3274, 14.097))   # top
            Line((-3.3274, 14.097), (-3.3274, 9.4234))   # left
            Line((-3.3274, 9.4234), (3.3274,  9.4234))   # bottom
        make_face()
    extrude(amount=-1.524)
# box 5
    with BuildSketch(Plane.XY.offset(12.776)) as box5:
        with BuildLine():
            Polyline((4.9403, 10.795),
                    (4.1783, 10.795),
                    (4.1783, 12.573),
                    (4.9403, 12.573), close=True)
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=0.381, mode= Mode.SUBTRACT)

# bottom step
    with BuildSketch(Plane.XY.offset(12.776)) as box6:
        with BuildLine():
            Polyline((3.3465, 7.2644),
                    (4.9403, 7.2644),
                    (4.9403, 8.4074),
                    (3.3465, 8.4074), close=True)
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=-3)

# first arc
    with BuildSketch(Plane.YZ.offset(2.032)) as box7:
        with BuildLine() as boxseven:
        # Line 1: start → second point
            Line((5.588, 2.921), (4.445, 2.921))
            RadiusArc((4.445, 2.921), (4.1387, 0.0), radius=5.6739)
            Line((4.1387, 0.0), (5.588, 0.0))
            Line((5.588, 0.0), (5.588, 2.921))          # left rise
        make_face()
    extrude(amount=-4.064, mode=Mode.SUBTRACT)
#
    with BuildSketch(Plane.YZ.offset(3.3465)) as box8:
        with BuildLine() as boxeight:

            Line((4.445,  2.921), (5.588,  2.921))   # bottom
            Line((5.588,  2.921), (5.588,  5.461))   # right rise
            Line((5.588,  5.461), (5.1256, 5.461))   # top
            Line((5.1256, 5.461), (4.445,  2.921))   # closing diagonal

        make_face()
    extrude(amount=-3.3465*2, mode= Mode.SUBTRACT)

    with BuildSketch(Plane.YZ.offset(2.032)) as box9:
        with BuildLine() as boxnine:

            Line((5.1256, 5.461),  (5.588, 7.1867))  # diagonal rise
            Line((5.588,  7.1867), (5.588, 5.461))   # right drop
            Line((5.588,  5.461),  (5.1256, 5.461))  # bottom close

        make_face()
    extrude(amount=-2.032*2, mode=Mode.SUBTRACT)
# pins
#1
    with BuildSketch(Plane.YZ.offset(2.769)) as box10:
        with BuildLine() as boxten:

            Line((11.0936, 11.2522), (11.4932, 11.2522))  # top horizontal
            Line((11.4932, 11.2522), (14.097,  6.1726))   # diagonal drop
            Line((14.097,  6.1726),  (14.097,  5.3931))   # right drop
            Line((14.097,  5.3931),  (11.0936, 11.2522))  # closing diagonal

        make_face()
    extrude(amount=-0.457)
# #2
    with BuildSketch(Plane.YZ.offset(1.753)) as box10:
        with BuildLine() as boxten:

            Line((11.0936, 11.2522), (11.4932, 11.2522))  # top horizontal
            Line((11.4932, 11.2522), (14.097,  6.1726))   # diagonal drop
            Line((14.097,  6.1726),  (14.097,  5.3931))   # right drop
            Line((14.097,  5.3931),  (11.0936, 11.2522))  # closing diagonal

        make_face()
    extrude(amount=-0.457)
#     #3
    with BuildSketch(Plane.YZ.offset(0.737)) as box10:
        with BuildLine() as boxten:

            Line((11.0936, 11.2522), (11.4932, 11.2522))  # top horizontal
            Line((11.4932, 11.2522), (14.097,  6.1726))   # diagonal drop
            Line((14.097,  6.1726),  (14.097,  5.3931))   # right drop
            Line((14.097,  5.3931),  (11.0936, 11.2522))  # closing diagonal

        make_face()
    extrude(amount=-0.457)
    #4
    with BuildSketch(Plane.YZ.offset(-0.2794)) as box10:
        with BuildLine() as boxten:

            Line((11.0936, 11.2522), (11.4932, 11.2522))  # top horizontal
            Line((11.4932, 11.2522), (14.097,  6.1726))   # diagonal drop
            Line((14.097,  6.1726),  (14.097,  5.3931))   # right drop
            Line((14.097,  5.3931),  (11.0936, 11.2522))  # closing diagonal

        make_face()
    extrude(amount=-0.457)
    5
    with BuildSketch(Plane.YZ.offset(-1.295)) as box10:
        with BuildLine() as boxten:

            Line((11.0936, 11.2522), (11.4932, 11.2522))  # top horizontal
            Line((11.4932, 11.2522), (14.097,  6.1726))   # diagonal drop
            Line((14.097,  6.1726),  (14.097,  5.3931))   # right drop
            Line((14.097,  5.3931),  (11.0936, 11.2522))  # closing diagonal

        make_face()
    extrude(amount=-0.457)
    #6
    with BuildSketch(Plane.YZ.offset(-2.311)) as box10:
        with BuildLine() as boxten:

            Line((11.0936, 11.2522), (11.4932, 11.2522))  # top horizontal
            Line((11.4932, 11.2522), (14.097,  6.1726))   # diagonal drop
            Line((14.097,  6.1726),  (14.097,  5.3931))   # right drop
            Line((14.097,  5.3931),  (11.0936, 11.2522))  # closing diagonal

        make_face()
    extrude(amount=-0.457)

#bottom pins
    with BuildSketch(Plane.XZ) as holes:

        # Rectangle 1
        with BuildLine():
            Polyline((3.4036, 17.272),  (2.9464, 17.272),
                    (2.9464, 16.9164), (3.4036, 16.9164), close=True)
        make_face()

        # Rectangle 2
        with BuildLine():
            Polyline((2.1336, 14.732),  (2.1336, 14.3764),
                    (1.6764, 14.3764), (1.6764, 14.732),  close=True)
        make_face()

        # Rectangle 3
        with BuildLine():
            Polyline((0.8636, 17.272),  (0.4064, 17.272),
                    (0.4064, 16.9164), (0.8636, 16.9164), close=True)
        make_face()

        # Rectangle 4
        with BuildLine():
            Polyline((-0.4064, 14.732),  (-0.4064, 14.3764),
                    (-0.8636, 14.3764), (-0.8636, 14.732),  close=True)
        make_face()

        # Rectangle 5
        with BuildLine():
            Polyline((-2.9464, 14.732),  (-2.9464, 14.3764),
                    (-3.4036, 14.3764), (-3.4036, 14.732),  close=True)
        make_face()

        # Rectangle 6
        with BuildLine():
            Polyline((-2.1336, 17.272),  (-2.1336, 16.9164),
                    (-1.6764, 16.9164), (-1.6764, 17.272),  close=True)
        make_face()

    extrude(amount=-4.318)

#semicylinder 
    with BuildSketch(Plane.XY.offset(8.712)) as cy:
        with Locations((0,4.318)): 
            Circle(0.508)
    extrude(amount=4.242 )

#circular pins

    with BuildSketch(Plane.XZ.offset(-4.318)) as box11:
        with BuildLine() as boxeleven:

            Line((-3.6068, 7.6962), (-3.6068, 7.5508))           # right drop
            RadiusArc((-3.6068, 7.5508), (-6.5532, 7.5464), radius=1.6122)  # arc
            Line((-6.5532, 7.5464), (-6.5532, 7.6962))           # left rise
            Line((-6.5532, 7.6962), (-3.6068, 7.6962))           # top close

        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=4.318)

    with BuildSketch(Plane.XZ.offset(-4.318)) as box12:
        with BuildLine() as boxtwelve:

            Line((-6.5532, 8.7122), (-6.5532, 8.8608))                       # left rise
            RadiusArc((-6.5532, 8.8608), (-3.6068, 8.8608), radius=1.6129)  # arc
            Line((-3.6068, 8.8608), (-3.6068, 8.7122))                       # right drop
            Line((-3.6068, 8.7122), (-6.5532, 8.7122))                       # bottom close

        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=4.318)


    chamfer(part.edges()[113], length=0.5)
    chamfer(part.edges()[81], length=0.5)
    chamfer(part.edges()[79], length=0.5)
    chamfer(part.edges()[127], length=0.5)
    # bottom_face = part.faces().sort_by(Axis.Y)[0]8179
    # chamfer(bottom_face.edges(), length=0.125)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '132_generated.stl')