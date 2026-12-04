# 650 1st Products
# 299 Products
from build123d import *
from ocp_vscode import show
l= 5.3
b= 10.2
rex= 1.75/2
n1 = -3.793-0.85
offsets = [n1 + (i-1)*0.7 for i in range(1, 15)]
with BuildPart() as part:
    with BuildSketch() as rect:
        # with Locations((0, 0)):
        Rectangle(l,b)
    extrude(amount=rex)
    top_face = part.faces().sort_by(Axis.Z)[-1]
    chamfer(top_face.edges(), length=0.874, length2=.18)
    mirror(about=Plane.XY)
    # now pins
    with BuildSketch(Plane.XY.offset(rex)) as rect:
        with Locations((1.714,-4.221 )):
            Circle(0.778/2)
    extrude(amount=-0.1, mode= Mode.SUBTRACT)
#pins 
    for offset in offsets:
        with BuildSketch(Plane.ZX.offset(offset)) as box11:
            with BuildLine() as pin:
                Line((0.0798,  2.621),   (0.0798,  3.125))
                RadiusArc((0.0798,  3.125),   (-0.0952, 3.3),    radius=-0.175)
                Line((-0.0952, 3.3),    (-0.7909, 3.3002))
                RadiusArc((-0.7909, 3.3002), (-0.8128, 3.3215),  radius=+0.025)
                Line((-0.8128, 3.3215), (-0.8613, 3.666))
                Line((-0.8613, 3.666),  (-1.0098, 3.6451))
                Line((-1.0098, 3.6451), (-0.9614, 3.3007))
                RadiusArc((-0.9614, 3.3007), (-0.7881, 3.15),    radius=-0.1751)
                Line((-0.7881, 3.15),    (-0.0921, 3.1498))
                RadiusArc((-0.0921, 3.1498), (-0.0704, 3.1281), radius=0.025)
                Line((-0.0704, 3.1281), (-0.0702, 2.621))
                Line((-0.0702, 2.621),  (0.0798,  2.621))
            make_face()
            mirror(about=Plane.XZ)
        extrude(amount=0.3)
  # Base Plate
    with BuildSketch(Plane.XY.offset(-1.0098)) as rect:
        # with Locations((1.714,-4.221 )):
            Rectangle(17.78, 35.56)
    extrude(amount= -1.6)
#unlooped code

    #holes. in base plate
    with BuildSketch(Plane.XY.offset(-1.0098)) as sk:
        with Locations(
            (7.62, -16.51),
            (7.62, -13.97),
            (7.62, -11.43),
            (7.62,  -8.89),
            (7.62,  -6.35),
            (7.62,  -3.81),
            (7.62,  -1.27),
        ):
            Circle(0.254)  # radius = dia/2 = 0.508/2
        mirror(about=Plane.XZ)
        mirror(about=Plane.YZ)
    extrude(amount=-1.6, mode= Mode.SUBTRACT)






show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  

# vol diff = 0.87%
export_stl(part.part, '500_generated.stl')