# from build123d import *
# from ocp_vscode import show

# d_big = 22.28

# with BuildPart() as dot:
#     with BuildSketch(Plane.XY) as sketch:
#         Circle(d_big/2)
#     extrude(amount=26.72)
#     chamfer(dot.edges().filter_by(GeomType.CIRCLE),length=6)
#     # top_face = dot.faces().sort_by(Axis.Z)[-1]
#     offset(
#         amount=-0.8,
#         # openings=top_face
#     )
# # vol = dot.part.volume

# # print(f"Volume = {vol:.2f} mm³")   

# show(dot)

# export_stl(dot.part, "/Users/softage/Downloads/Digital Clock/dot_part_coded.stl")

from build123d import *
from ocp_vscode import show

d_big = 20
wall_thickness = 0.8

with BuildPart() as dot:
    with BuildSketch(Plane.XY) as sketch:
        Circle(d_big/2)
    extrude(amount=26.72)
    chamfer(dot.edges().filter_by(GeomType.CIRCLE), length=6)
    
    # Create inner cylinder to be subtracted
    with BuildPart() as inner:
        with BuildSketch(Plane.XY.offset(wall_thickness)) as inner_sketch:
            Circle(d_big/2 - wall_thickness)
        extrude(amount=26.72 - (2 * wall_thickness))
        # Chamfer the inner cylinder
        chamfer(inner.edges().filter_by(GeomType.CIRCLE), length=6)
    
    # Subtract the chamfered inner cylinder
    add(inner.part, mode=Mode.SUBTRACT)

show(dot)
vol = dot.part.volume

print(f"Volume = {vol:.2f} mm³")   
export_stl(dot.part, "/Users/softage/Digital Clock/dot/generated_dot.stl")