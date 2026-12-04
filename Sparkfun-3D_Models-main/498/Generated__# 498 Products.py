# 498 Products

from build123d import*
from ocp_vscode import show


r=0.5
with BuildPart() as part:
    with BuildSketch () as rect:
        Rectangle(25.4,12.7)
    extrude(amount= 1.6)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
            (8.89,  5.08),
            (6.35,  5.08),
            (3.81,  5.08),
            (1.27,  5.08),
            (-1.27, 5.08),
            (-3.81, 5.08),
            (-6.35, 5.08),
            (-8.89, 5.08),
        ):
            Circle(r)
            mirror(about=Plane.XZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)
    # mirror(about=Plane.XY)

    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations(
       (0.127, 0.508),
    (-1.143, 2.286),
    (-6.731, 2.794),
    (-5.461, 2.159),
    (-5.08, 0.635),
    (-5.461, -0.762),
    (-6.223, -1.778),

        ):
            Circle(r/2)
            # mirror(about=Plane.XZ)
    extrude(amount=1.6, mode=Mode.SUBTRACT)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '498_generated.stl')
