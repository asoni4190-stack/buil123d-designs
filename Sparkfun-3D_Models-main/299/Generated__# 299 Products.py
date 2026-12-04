# 299 Products
from build123d import *
from ocp_vscode import show
l= 5.6
b= 8.5
rex= 1
n1 = -3.793
offsets = [n1 + (i-1)*0.65 for i in range(1, 13)]
with BuildPart() as part:
    with BuildSketch() as rect:
        # with Locations((0, 0)):
        Rectangle(l,b)
    extrude(amount=rex)
    top_face = part.faces().sort_by(Axis.Z)[-1]
    chamfer(top_face.edges(), length=0.9999, length2=.3)
    mirror(about=Plane.XY)
    # now pins
    with BuildSketch(Plane.XY.offset(rex)) as rect:
        with Locations((1.614,-3.064 )):
            Circle(1.112/2)
    extrude(amount=-0.1, mode= Mode.SUBTRACT)
#pins 
    for offset in offsets:
        with BuildSketch(Plane.ZX.offset(offset)) as box11:
            with BuildLine() as pin:
                Line((0.0798,  2.771),   (0.0798,  3.275))
                RadiusArc((0.0798,  3.275),   (-0.0952, 3.45),    radius=-0.175)
                Line((-0.0952, 3.45),    (-0.7909, 3.4502))
                RadiusArc((-0.7909, 3.4502), (-0.8128, 3.4715),  radius=+0.025)
                Line((-0.8128, 3.4715), (-0.8613, 3.816))
                Line((-0.8613, 3.816),  (-1.0098, 3.7951))
                Line((-1.0098, 3.7951), (-0.9614, 3.4507))
                RadiusArc((-0.9614, 3.4507), (-0.7881, 3.3),    radius=-0.1751)
                Line((-0.7881, 3.3),    (-0.0921, 3.2998))
                RadiusArc((-0.0921, 3.2998), (-0.0704, 3.2781), radius=0.025)
                Line((-0.0704, 3.2781), (-0.0702, 2.771))
                Line((-0.0702, 2.771),  (0.0798,  2.771))
            make_face()
            mirror(about=Plane.XZ)
        extrude(amount=0.38)

#unlooped code
show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '299_generated.stl')