# 338 Products

from build123d import *
from ocp_vscode import show
r_big= 10
r_small= 17.5/2
big_ex= 2.9
small_ex= 0.3

#bigger circle
with BuildPart() as part:
    with BuildSketch() as sk:
        Circle(r_big)
    extrude(amount=big_ex)  # raised text
# Small circle
    with BuildSketch(Plane.XY.offset(big_ex)) as sk:
        Circle(r_small)
    extrude(amount=small_ex)

# top most
    top_face = part.faces().sort_by(Axis.Z)[-1]
    fillet(top_face.edges(), radius=0.1)
# 3rd
    top_face = part.faces().sort_by(Axis.Z)[0]
    fillet(top_face.edges(), radius=0.15)
    # #2nd
    # top_face = part.faces().sort_by(Axis.Z)[1]
    # outer_edges = top_face.outer_wire().edges()2
    # fillet(outer_edges, radius=0.2)
    fillet(part.edges()[2], radius=1)
# first 
    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations((0,7)):
            Text("+", font_size=8, align=(Align.CENTER, Align.CENTER))
    extrude(amount=0.025, mode=Mode.SUBTRACT)  # raised text

    # CR2032
    # with BuildSketch(Plane.XY.offset(0)) as sk:
    #     with Locations((0,3)):
    #         Text("CR2032", font_size=3, align=(Align.CENTER, Align.CENTER))
    # extrude(amount=0.025, mode=Mode.SUBTRACT)  # raised text
    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations((0,3)):
            Text("CR2032", font_size=3, align=(Align.CENTER, Align.CENTER))
        scale(by=(-1, 1, 1))
    extrude(amount=0.025, mode=Mode.SUBTRACT)
# lith batt
    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations((0,0.64)):
            Text("LITHIUM BATTERY", font_size=2, align=(Align.CENTER, Align.CENTER))
        scale(by=(-1, 1, 1))
    extrude(amount=0.025, mode=Mode.SUBTRACT)
# 3V
    with BuildSketch(Plane.XY.offset(0)) as sk:
        with Locations((0,-5.5)):
            Text("3V", font_size=3, align=(Align.CENTER, Align.CENTER))
        scale(by=(-1, 1, 1))
    extrude(amount=0.025, mode=Mode.SUBTRACT)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  

#Unable to fetch source volume
export_stl(part.part, '338_generated.stl')