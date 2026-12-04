# 496 Products

from build123d import*
from ocp_vscode import show


r=0.5
with BuildPart() as part:
    with BuildSketch () as rect:
        Rectangle(17.78,35.56)
    extrude(amount= 1.6)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
            (7.62, -16.51),
            (7.62, -13.97),
            (7.62, -11.43),
            (7.62, -8.89),
            (7.62, -6.35),
            (7.62, -3.81),
            (7.62, -1.27),
            (7.62, 1.27),
            (7.62, 3.81),
            (7.62, 6.35),
            (7.62, 8.89),
            (7.62, 11.43),
            (7.62, 13.97),
            (7.62, 16.51),
        ):
            Circle(r)
            mirror(about=Plane.YZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(           (2.54, 6.35),
            (2.54, 3.81),
            (2.54, -3.81),
            (2.54, -6.35),
        ):
            Circle(r/2)
            mirror(about=Plane.YZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)



show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '496_generated.stl')