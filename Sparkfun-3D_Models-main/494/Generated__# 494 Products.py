# 494 Products

from build123d import*
from ocp_vscode import show



with BuildPart() as part:
    with BuildSketch () as rect:
        Rectangle(11.176,15.24)
    extrude(amount= 1.6)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
            (-3.81, 1.27),(3.81, 1.27),
            (-3.81, -1.27),(3.81, -1.27),
            (-3.81, -3.81),(3.81, -3.81),
            (-3.81, -6.35),(3.81, -6.35),):
            Circle(0.5)  # radius = dia/2 = 0.5/2
    extrude(amount=1.6, mode=Mode.SUBTRACT)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  

export_stl(part.part, '494_generated.stl')