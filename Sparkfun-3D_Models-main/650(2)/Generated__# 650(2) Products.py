# 650 2nd Products
# ft231xs
from build123d import *
from ocp_vscode import show
l= 3.81
b= 8.56
rex= 1.5/2
n1 = -2.984
offsets = [n1 + (i-1)*0.633 for i in range(1, 11)]
with BuildPart() as part:
    with BuildSketch() as rect:
        # with Locations((0, 0)):
        Rectangle(l,b)
    extrude(amount=rex)
    top_face = part.faces().sort_by(Axis.Z)[-1]
    chamfer(top_face.edges(), length=0.74999, length2=.16)
    mirror(about=Plane.XY)
    # now pins
    with BuildSketch(Plane.XY.offset(rex)) as rect:
        with Locations((0.845,-3.371 )):
            Circle(0.778/2)
    extrude(amount=-0.1, mode= Mode.SUBTRACT)
#pins 
    for offset in offsets:
        with BuildSketch(Plane.ZX.offset(offset)) as box11:
            with BuildLine() as pin:
                Line((0.0798,  1.8),   (0.0798,  2.304))
                RadiusArc((0.0798,  2.304),   (-0.0952, 2.479),    radius=-0.175)
                Line((-0.0952, 2.479),    (-0.7909, 2.4792))
                RadiusArc((-0.7909, 2.4792), (-0.8128, 2.5005),  radius=+0.025)
                Line((-0.8128, 2.5005), (-0.8613, 2.845))
                Line((-0.8613, 2.845),  (-1.0098, 2.8241))
                Line((-1.0098, 2.8241), (-0.9614, 2.4797))
                RadiusArc((-0.9614, 2.4797), (-0.7881, 2.329),    radius=-0.1751)
                Line((-0.7881, 2.329),    (-0.0921, 2.3288))
                RadiusArc((-0.0921, 2.3288), (-0.0704, 2.3071), radius=0.025)
                Line((-0.0704, 2.3071), (-0.0702, 1.8))
                Line((-0.0702, 1.8),  (0.0798,  1.8))
            make_face()
            mirror(about=Plane.XZ)
        extrude(amount=0.254)

#unlooped code
show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '650(2)_generated.stl')
# vol diff = 0.87%