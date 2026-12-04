from build123d import *
from ocp_vscode import show

length= 27.155
width= 32.558
with BuildPart() as btw_block:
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

show(btw_block)

export_stl(btw_block.part , "/Users/softage/Downloads/Digital Clock/between_block.stl")