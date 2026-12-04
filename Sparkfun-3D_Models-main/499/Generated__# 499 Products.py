# 499 Products



from build123d import*
from ocp_vscode import show


r=0.5
with BuildPart() as part:
    with BuildSketch () as rect:
        Rectangle(20.32,25.4)
    extrude(amount= 1.6)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
            (8.89, -11.43),
            (8.89, -8.89),
            (8.89, -6.35),
            (8.89, -3.81),
            (8.89, -1.27),
            (8.89,  1.27),
            (8.89,  3.81),
            (8.89,  6.35),
            (8.89,  8.89),
            (8.89,  11.43),
        ):
            Circle(r)
            mirror(about=Plane.YZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '499_generated.stl')