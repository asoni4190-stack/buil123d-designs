from build123d import*
from ocp_vscode import show

l= 70.3
b= 58.2
t= 0.6
base= 0.8
chmfr= 13
h=5

with BuildPart() as middle:
    with BuildSketch(Plane.XY) as sketch:
        Rectangle(l, b)
    extrude(amount=base)

    chamfer(middle.edges().filter_by(Axis.Z),length=chmfr)

    # Step 2: Wall on top face
    top_face = middle.faces().sort_by(Axis.Z)[-1]
    with BuildSketch(top_face) as wall_sketch:
        outer = Rectangle(l, b)
        chamfer(wall_sketch.vertices(), length=chmfr)
        offset(amount=-t, mode=Mode.SUBTRACT)
    extrude(amount=4.2)


show(middle)

export_stl(middle.part , "/Users/softage/Downloads/Digital Clock/middle.stl")

vol = middle.part.volume

print(f"Volume = {vol:.2f} mm³")   