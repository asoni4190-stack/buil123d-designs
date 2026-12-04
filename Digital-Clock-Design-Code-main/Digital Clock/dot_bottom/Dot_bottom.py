from build123d import *
from ocp_vscode import show

length= 57
width= 32.56
with BuildPart() as dt_btm:
    with BuildSketch(Plane.XY) as sketch:
        Rectangle(length, width)
    extrude(amount=5)

    with BuildSketch(Plane.XY.offset(5)) as hollow:
        Rectangle(length - 2, width - 2)
    extrude(amount=-4, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.YZ.offset(length/2)) as hole:
        with Locations((0, 2.5)):
            Circle(1.5)
    extrude(amount=-length, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY) as hole:
        with Locations((0,1.8)):
            Circle(7.28/2)
    extrude(amount=1, mode=Mode.SUBTRACT)
show(dt_btm)

export_stl(dt_btm.part , "/Users/softage/Downloads/Digital Clock/dot_bottom.stl")
