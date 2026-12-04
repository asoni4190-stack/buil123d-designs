# 8084 Products

from build123d import *
from ocp_vscode import show
# l= 29
# b=12
# rex=2.7
with BuildPart() as part:
    with BuildSketch(Plane.YZ.offset(-3.5)) as sk:
        with BuildLine():
            Polyline(
                (-2.3, -3.5),
                (-2.3,  3.5),
                ( 2.7,  3.5),
                ( 6.1,  2.0),
                ( 6.1, -3.5),
                close=True
            )
        make_face()
    extrude(amount=7)
    with BuildSketch(Plane.ZX.offset(6.1)) as sk:
        with Locations((-0.1, -1.75), (-0.1,1.75)):
            Circle(1.25)
        # mirror(about=Plane.YZ.offset(0))
    extrude(amount=-0.5, mode= Mode.SUBTRACT)
    # now pins
    with BuildSketch(Plane.ZX.offset(-2.3)) as sk:
        with Locations((-0.1, -1.75), (-0.1,1.75)):
            Circle(0.45)
        # mirror(about=Plane.YZ.offset(0))
    extrude(amount=-3.8)

    chamfer(part.faces().sort_by(Axis.Y)[0].edges(), length=1, length2=0.372)
    chamfer(part.faces().sort_by(Axis.Y)[1].edges(), length=1, length2=0.372)
# # female pins slot 
    with BuildSketch(Plane.XY.offset(-3)) as sk:
        with Locations(( -1.75, -0.3), (1.75, -0.3)):
            Circle(1)
        # mirror(about=Plane.YZ.offset(0))
    extrude(amount=6.5, mode=Mode.SUBTRACT)
# rectangle holes 
    with BuildSketch(Plane.XY.offset(3.5)) as sk:
        with BuildLine():
            Polyline(
                (-3.25, -1.8),
                (-0.25, -1.8),
                (-0.25,  2.2),
                (-3.25,  2.2),
                close=True
            )
        make_face()
    extrude(amount=-0.515, mode= Mode.SUBTRACT)
 
    with BuildSketch(Plane.XY.offset(3.5)) as sk:
        with BuildLine():
            Polyline(
                (0.25, -1.8),
                (3.25, -1.8),
                (3.25,  2.2),
                (0.25,  2.2),
                close=True
            )
        make_face()
    extrude(amount=-0.515, mode= Mode.SUBTRACT)




# holders 
    with BuildSketch(Plane.YZ.offset(-2.5)) as sk:
        with BuildLine():
            Polyline(
                (-0.8617, -2.3881),
                (-0.9612, -2.3783),
                (-0.5649,  1.6344),
                ( 0.3889,  3.1),
                ( 1.3787,  3.1),
                ( 1.3787,  3.0),
                ( 0.3613,  3.0),
                ( 0.3613,  2.8742),
                (-0.4678,  1.6003),
                close=True
            )
        make_face()
    extrude(amount=1.5)


    with BuildSketch(Plane.YZ.offset(1)) as sk:
        with BuildLine():
            Polyline(
                (-0.8617, -2.3881),
                (-0.9612, -2.3783),
                (-0.5649,  1.6344),
                ( 0.3889,  3.1),
                ( 1.3787,  3.1),
                ( 1.3787,  3.0),
                ( 0.3613,  3.0),
                ( 0.3613,  2.8742),
                (-0.4678,  1.6003),
                close=True
            )
        make_face()
    extrude(amount=1.5)

#. + on top 
    with BuildSketch(Plane.XZ.offset(-5.6)) as sk:
        with BuildLine():
            Polyline(
                (-2.642, -0.2366),
                (-2.642,  0.0134),
                (-1.875,  0.0134),
                (-1.875,  0.9675),
                (-1.625,  0.9675),
                (-1.625,  0.0134),
                (-0.7677,  0.0134),
                (-0.7677, -0.2366),
                (-1.625,  -0.2366),
                (-1.625,  -1.1908),
                (-1.875,  -1.1908),
                (-1.875,  -0.2366),
                close=True
            )
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=0.25, mode= Mode.SUBTRACT)

#unlooped code
show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '8084_generated.stl')