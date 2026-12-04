
from build123d import *
from ocp_vscode import show

ext= 10
with BuildPart() as seg:
    #first rectangle
    with BuildSketch() as rect:
        with Locations((41.2,35.15)):
            Rectangle(82.4,70.3)
    extrude(amount=ext)

    top_edges = seg.faces().sort_by(Axis.Y)[-1].edges().filter_by(Axis.Z)
    chamfer(top_edges, length=2.5)

# trapizoid 1
    with BuildSketch() as re:
        #left and right trapizoid
        #left
        with Locations(Location((13.4/2, 35.15), 90)):
            Trapezoid(65.3, 13.4, 134.5, 134.5)
        #right
        with Locations(Location((82.4 - 13.4/2, 35.15), -90)):
            Trapezoid(65.3, 13.4, 134.5, 134.5)

        #top trapizoid
        with Locations(Location((82.4/2, 70.3-13.4/2), 0)):
            Trapezoid(77.4, 13.4, 135, 135)
        with Locations(Location((82.4/2, 13.4/2), 180)):
            Trapezoid(77.4, 13.4, 135, 135)
# rectangle of centre
        with Locations ((82.4/2,70.3/2)):
            Rectangle(50.6,37.5)
        
    extrude(amount=ext, mode=Mode.SUBTRACT )

    mirror(about=Plane.XZ)

show(seg)
vol = seg.part.volume

print(f"Volume = {vol:.2f} mm³")  

export_stl(seg.part , "/Users/softage/Downloads/Digital Clock/between_segment.stl")