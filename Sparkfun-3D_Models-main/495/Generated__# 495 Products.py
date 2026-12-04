# 495 Products

from build123d import*
from ocp_vscode import show



with BuildPart() as part:
    with BuildSketch () as rect:
        Rectangle(17.76,25.4)
    extrude(amount= 1.6)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
            (7.62, 11.43),
            (7.62, 8.89),
            (7.62, 6.35),
            (7.62, 3.81),
            (7.62, 1.27),
            (7.62, -1.27),
            (7.62, -3.81),
            (7.62, -6.35),
            (7.62, -8.89),
            (7.62, -11.43),
        ):
            Circle(0.5)
            mirror(about=Plane.YZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations((-1.27, 4.445),
        (-1.27, -4.445),):
            Circle(0.25)
            mirror(about=Plane.YZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '495_generated.stl')