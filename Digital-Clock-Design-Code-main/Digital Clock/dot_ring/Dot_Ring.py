from build123d import *
from ocp_vscode import show


d1 = 24.58
d2 = 22.58
with BuildPart() as dot_ring:
    with BuildSketch(Plane.XY) as sketch:
        Circle(d1/2) 
    extrude(amount=10)

    with BuildSketch(Plane.XY) as hollow:
        Circle(d2/2)
    extrude(amount=10, mode=Mode.SUBTRACT)
show(dot_ring)

export_stl(dot_ring.part , "/Users/softage/Digital Clock/dot_ring/generated_dot_ring.stl")