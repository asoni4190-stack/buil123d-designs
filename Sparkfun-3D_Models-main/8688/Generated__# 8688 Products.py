# 8688 Products 
from build123d import*
from ocp_vscode import show

with BuildPart() as part:
    with BuildSketch() as bs_cir:
        Rectangle(10.16,10.16)
    extrude(amount= 1.6)

    with BuildSketch() as bs_cir:
        with Locations((-3.81,0),(-3.81,2.5),(-3.81,-2.5)):
            Circle(0.508)
    extrude(amount= 1.6, mode= Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(1.6)) as sk:
        # rectangle 1
        with BuildLine():
            Polyline(
                (1.032,  1.238),
                (3.032,  1.238),
                (3.032, -2.762),
                (1.032, -2.762),
                close=True
            )
        make_face()
        # rectangle 2
        with BuildLine():
            Polyline(
                (1.532, 3.012),
                (1.532, 3.592),
                (2.532, 3.592),
                (2.532, 3.012),
                close=True
            )
        make_face()
    extrude(amount=0.45)
# top 
    with BuildSketch(Plane.XY.offset(1.6+0.45)) as sk:
        with BuildLine():
            Polyline(
                (3.032, -1.962),
                (3.032,  0.438),
                (1.032,  0.438),
                (1.032, -1.962),
                close=True
            )
        make_face()
    extrude(amount=0.6)
show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '8688_generated.stl')