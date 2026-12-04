#97 Products

from build123d import *
from ocp_vscode import show
l=5.99
# b=3.2
bh= 3.6
bcfr= .15
Rbig= 1.75
rsml= 0.6
b2= 3.77/2
# filr= 0.4
top_face_fillet= 0.15
with BuildPart() as part: 
    #base rectangle
    with BuildSketch() as base:
        Rectangle(l,l)
        fillet(base.vertices(), radius=bcfr)
    extrude(amount= bh)
# #upper rectangle
    with BuildSketch(Plane.XY.offset(bh)) as base2:
        Circle(Rbig)
#         fillet(base2.vertices(), radius=filr)
    extrude(amount= 1.4)

    #small 4 circles 
    with BuildSketch(Plane.XY.offset(bh)) as base2:
        with Locations((b2,b2),(b2,-b2),(-b2,-b2),(-b2,b2)):
            Circle(rsml)
#         f
    extrude(amount= 0.4)
# # fillet on top face 
    topfill= part.faces().sort_by(Axis.Z)[-1]
    fillet (topfill.edges(), radius=top_face_fillet)
# #legs
    with BuildSketch(Plane.YZ.offset(2.995)) as leg:
        with Locations((2.245,0.45)):
            Rectangle(0.71,0.3)
#         Rectangle(2.6,b)
    extrude(amount= 0.455)
    #bent part


    pts = [
    (3.15, -0.45+0.75),
    (3.15, -1.4939+0.75),
    (3.631, -2.5714+0.75),
    (3.3332, -3.5838+0.75),
    (3.1622, -4.1654+0.75),
    (3.45, -4.25+0.75),
    (3.6211, -3.6684+0.75),
    (3.95, -2.55+0.75),
    (3.45, -1.43+0.75),
    (3.45, -0.15+0.75),
]
    with BuildSketch(Plane.XZ.offset(-2.245+0.71/2)) as legbent:
        # with Locations((5.99/2+0.455,0.3)):
        #     Rectangle(0.71,0.3)
        with BuildLine() as bl:
            Polyline(*pts, close=True)   
        make_face()                       

    extrude(amount= -0.71)


    chamfer(part.edges()[23], length=.6, length2=.35)

    chamfer(part.edges()[42], length=.35, length2=.6)
##2342l
    mirror(about=Plane.XZ)
    mirror(about=Plane.YZ)

show(part)

vol = part.part.volume

print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '97_generated.stl')