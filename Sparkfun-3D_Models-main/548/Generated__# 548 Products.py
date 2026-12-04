# 548 Products
# # Sim holder


from build123d import*
from ocp_vscode import show



with BuildPart() as part:
    #1st
    
# back
    with BuildSketch(Plane.XY.offset(-1.1)) as sk:
        with BuildLine():
            Polyline(
                (-13.151, -7.7),
                (-13.151, -4.61),
                (-11.151, -4.61),
                (-11.151,  4.61),
                (-13.151,  4.61),
                (-13.151,  7.7),
                ( 16.549,  7.7),
                ( 16.549,  4.61),
                ( 12.549,  4.61),
                ( 12.549, -4.61),
                ( 16.549, -4.61),
                ( 16.549, -7.7),
                close=True
            )
        make_face()
    extrude(amount=0.9)
#cut 
    with BuildSketch(Plane.XY.offset(-1.1)) as sk:
        with BuildLine():
            Polyline(
                (-3.4651,  0.77),
                (-3.4651,  1.77),
                (-9.8412,  1.77),
                (-9.8412,  0.77),
                close=True
            )
        make_face()
        with BuildLine():
            Polyline(
    (-3.4651, -1.77),
    (-3.4651, -0.77),
    (-9.8412, -0.77),
    (-9.8412, -1.77),
                close=True
            )
        make_face()
        with BuildLine():
            Polyline(
    (-3.4651, -3.31),
    (-9.8412, -3.31),
    (-9.8412, -4.31),
    (-3.4651, -4.31),
                close=True
            )
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=0.9, mode= Mode.SUBTRACT)



    with BuildSketch(Plane.XZ.offset(-0.865)) as sk:
        with BuildLine():
            Line((-3.7068, -0.1), (-5.976, -0.1))
            RadiusArc((-5.976, -0.1), (-7.409, -0.2), radius=-0.72)
            Line((-7.409, -0.2), (-7.409, -1.0))
            Line((-7.409, -1.0), (-13.151, -1.0))
            Line((-13.151, -1.0), (-13.151, -1.2))
            Line((-13.151, -1.2), (-7.209, -1.2))
            Line((-7.209, -1.2), (-7.209, -0.2))
            RadiusArc((-7.209, -0.2), (-6.1787, -0.3), radius=0.52)
            Line((-6.1787, -0.3), (-3.7068, -0.3))
            Line((-3.7068, -0.3), (-3.7068, -0.1))
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=-0.8)

   
#2nd
    with BuildSketch(Plane.XZ.offset(0.865)) as sk:
        with BuildLine():
            Line((-3.7068, -0.1), (-5.976, -0.1))
            RadiusArc((-5.976, -0.1), (-7.409, -0.2), radius=-0.72)
            Line((-7.409, -0.2), (-7.409, -1.0))
            Line((-7.409, -1.0), (-13.151, -1.0))
            Line((-13.151, -1.0), (-13.151, -1.2))
            Line((-13.151, -1.2), (-7.209, -1.2))
            Line((-7.209, -1.2), (-7.209, -0.2))
            RadiusArc((-7.209, -0.2), (-6.1787, -0.3), radius=0.52)
            Line((-6.1787, -0.3), (-3.7068, -0.3))
            Line((-3.7068, -0.3), (-3.7068, -0.1))
        make_face()

        mirror(about=Plane.YZ)
    extrude(amount=0.8)
# 3rd
    with BuildSketch(Plane.XZ.offset(4.215)) as sk:
        with BuildLine():
            Line((-3.7068, -0.1), (-5.976, -0.1))
            RadiusArc((-5.976, -0.1), (-7.409, -0.2), radius=-0.72)
            Line((-7.409, -0.2), (-7.409, -1.0))
            Line((-7.409, -1.0), (-13.151, -1.0))
            Line((-13.151, -1.0), (-13.151, -1.2))
            Line((-13.151, -1.2), (-7.209, -1.2))
            Line((-7.209, -1.2), (-7.209, -0.2))
            RadiusArc((-7.209, -0.2), (-6.1787, -0.3), radius=0.52)
            Line((-6.1787, -0.3), (-3.7068, -0.3))
            Line((-3.7068, -0.3), (-3.7068, -0.1))
        make_face()

        mirror(about=Plane.YZ)
    extrude(amount=-0.8)

    with BuildSketch(Plane.XY.offset(1.2)) as sk:
        with BuildLine():
            Polyline(
                (-13.151, 6.8),
                (-13.151, 7.7),
                (-10.151, 7.7),
                (-10.151, 6.8),
                close=True
            )
        make_face()
        mirror(about=Plane.XZ)
    extrude(amount=-1.4)
# back part finished

    with BuildSketch(Plane.XY.offset(1.2)) as sk:
        with BuildLine():
            Line((16.549, 8.6), (-6.8516, 8.6))
            Line((-6.8516, 8.6), (-11.651, 7.7))
            Line((-11.651, 7.7), (-6.8516, 7.7))
            Line((-6.8516, 7.7), (-6.8516, 5.7023))
            RadiusArc((-6.8516, 5.7023), (-6.8516, -5.7023), radius=-6.35)
            Line((-6.8516, -5.7023), (-6.8516, -7.7))
            Line((-6.8516, -7.7), (-11.651, -7.7))
            Line((-11.651, -7.7), (-6.8516, -8.6))
            Line((-6.8516, -8.6), (16.549, -8.6))
            Line((16.549, -8.6), (16.549, -7.7))
            Line((16.549, -7.7), (7.6366, -7.7))
            Line((7.6366, -7.7), (7.6366, -5.7023))
            RadiusArc((7.6366, -5.7023), (7.6366, 5.7023), radius=-6.35)
            Line((7.6366, 5.7023), (7.6366, 7.7))
            Line((7.6366, 7.7), (16.549, 7.7))
            Line((16.549, 7.7), (16.549, 8.6))  # closing line missing!
        make_face()
    extrude(amount=- 0.9)

    with BuildSketch(Plane.XY.offset(1.2)) as sk:
        with BuildLine():
            RadiusArc((-5.14, -3.9434), (-2.9403, -3.9434), radius=-1.1)
            Line((-2.9403, -3.9434), (-2.9403, 3.9434))
            RadiusArc((-2.9403, 3.9434), (-5.14, 3.9434), radius=-1.1)
            Line((-5.14, 3.9434), (-5.14, -3.9434))  # closing line
        make_face()



        with BuildLine():
            RadiusArc((3.1508, -3.9434), (5.3505, -3.9434), radius=-1.1)  # min radius fix
            Line((5.3505, -3.9434), (5.3505, 3.9434))
            RadiusArc((5.3505, 3.9434), (3.1508, 3.9434), radius=-1.1)    # min radius fix
            Line((3.1508, 3.9434), (3.1508, -3.9434))  # closing arc
        make_face()
    extrude(amount=- 0.9, mode= Mode.SUBTRACT)





show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '548_generated.stl')