# 716 Products
from build123d import *
from ocp_vscode import show
with BuildPart() as part:
    with BuildSketch() as rect:
        Rectangle(20.32, 16.51)
    extrude(amount= 1.6)
#Biggest holes
    with BuildSketch() as c2:
        with Locations((5.715, -5.715),(-5.715,-5.715)):
            Circle(1.6)
    extrude(amount= 1.6, mode=Mode.SUBTRACT)
#1mm dia hole
    with BuildSketch() as c2:
        with Locations(
            (3.175,  0.635),
            (0.635,  0.635),
            (-1.905, 0.635),
            (-4.445, 0.635),
            (-3.175, 3.175),
            (-0.635, 3.175),
            (1.905,  3.175),
            (4.445,  3.175),
            (8.89,   6.985),
            (6.35,   6.985),
            (3.81,   6.985),
            (1.27,   6.985),
            (-1.27,  6.985),
            (-3.81,  6.985),
            (-6.35,  6.985),
            (-8.89,  6.985),
        ):
            Circle(0.5)
    extrude(amount= 1.6, mode=Mode.SUBTRACT)

show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '716_generated.stl')