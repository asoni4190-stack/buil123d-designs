# 8449 Products

from build123d import *
from ocp_vscode import show
radb= 5
rad_s= 4.75
rex_b= 3.4
rex_s = 0.15

with BuildPart() as part:
    with BuildSketch() as rect:
        # with Locations((0, 0)):
        Circle(radb)
    extrude(amount=rex_b)

    # now pins
    with BuildSketch(Plane.XY.offset(rex_b)) as rect:
        Circle(rad_s)
    extrude(amount=rex_s)
# rectangle 

    with BuildSketch(Plane.XY.offset(rex_b)) as rect:
        with Locations((0,5.771)):
            Rectangle(2,1.745)
    extrude(amount=-0.085)
# pipes 
    with BuildSketch(Plane.XZ.offset(0)) as rect:
        with Locations((0.5,rex_b-0.36),(-0.5,rex_b-0.36)):
            Circle(0.275)
    extrude(amount=-10)
#unlooped code
show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  

#sk_s1zhlfww_0EyRC9HJea3kqrKaaJUkU8jW
export_stl(part.part, '8449_generated.stl')