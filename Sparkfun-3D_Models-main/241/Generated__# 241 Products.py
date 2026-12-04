# 241 Products

from build123d import*
from ocp_vscode import show
l= 4.4
b=1.5
rex= 5.72
r2= 0.5
with BuildPart() as part:
    with BuildSketch() as rect:
        with Locations((1.8+l/2, 0)):
            Rectangle(l,b)
    extrude(amount=rex)

    with BuildSketch(Plane.XY.offset(rex)) as rect:
        with Locations((2.48+r2/2, 0),(5.02+r2/2,0)):
            Rectangle(r2,r2)
    extrude(amount=12.7)

    # with BuildSketch(Plane.XZ.offset(-b/2)) as rect: [ no need of buildsketch and selecting plane in sphere]
    with Locations((4,-b/2, 1.22)):
                Sphere(1.5/2)
    mirror(about=Plane.YZ)
show(part)


vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '241_generated.stl')