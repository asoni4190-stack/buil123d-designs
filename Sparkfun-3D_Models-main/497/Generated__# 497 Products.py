# 497 Products

from build123d import*
from ocp_vscode import show


r=0.5
with BuildPart() as part:
    with BuildSketch () as rect:
        Rectangle(15.24,10.16)
    extrude(amount= 1.6)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
            (6.35,  3.81),
            (6.35,  1.27),
            (-6.35, 3.81),
            (-6.35, 1.27),
            (6.35,  -3.81),
            (6.35,  -1.27),
            (-6.35, -3.81),
            (-6.35, -1.27),
        ):
            # Circle(r)
            Circle(r)


            mirror(about=Plane.YZ)
            mirror(about=Plane.XY)
    extrude(amount=1.6, mode=Mode.SUBTRACT)
    # mirror(about=Plane.XY)
show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '497_generated.stl')