
from build123d import *
from ocp_vscode import show
vrt= -12.1
with BuildPart() as hor_seg:

    with BuildSketch():

        # Draw rectangle using lines
        with BuildLine() as rect:
            l1 = Line((-50.9/2-vrt/2, -26.7/2), (-77.4/2-vrt/2, 0))
            l2 = Line((-77.4/2-vrt/2, 0), (-50.9/2-vrt/2, 26.7/2))
            l3 = Line((-50.9/2-vrt/2, 26.7/2), (50.9/2+vrt/2, 26.7/2))
            l4 = Line((50.9/2+vrt/2, 26.7/2), (77.4/2+vrt/2, 0))
            l5 = Line((77.4/2+vrt/2, 0), (50.9/2+vrt/2, -26.7/2))
            l6 = Line((50.9/2+vrt/2, -26.7/2), (-50.9/2-vrt/2, -26.7/2))

        # Convert closed wire into face
        make_face()

    # Extrude sketch
    extrude(amount=26.7)
    top_face = hor_seg.faces().sort_by(Axis.Z)[-1]
    chamfer(top_face.edges(), length=7.482)

    btm_face = hor_seg.faces().sort_by(Axis.Z)[0]
    chamfer(btm_face.edges(), length=7.482)

    # Get top face
    top_face = hor_seg.faces().sort_by(Axis.Z)[-1]

    # Shell inward while removing top face
    offset(
        amount=-0.865,
        openings=top_face
    )

show(hor_seg)



export_stl(hor_seg.part , "/Users/softage/Downloads/Digital Clock/vertial_segment.stl")