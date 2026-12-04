
from build123d import *
from ocp_vscode import show
# Parameters
offset_value = 1.5      
height = 7           
# Create part
with BuildPart() as partt:
    # Create sketch
    with BuildSketch() as sketch:
        #inner sketch
        with BuildLine() as square_lines:
            l1= Line((-42.4,0),(-42.4,2.31))
            l2= Line((-42.4,2.31),(-55.8, 15.71))
            l3= Line((-55.8, 15.71),(-55.8, 55.31))
            l4= Line((-55.8, 55.31),(-26,85.11))
            l5= Line((-26,85.11),(26,85.11))
            l6= Line((26,85.11),(55.8,55.31))
            l7= Line((55.8,55.31), (55.8,15.71))
            l8= Line((55.8,15.71),(42.4,2.31))
            l9= Line((42.4,2.31),(42.4,0))
            l10= Line((42.4,0),(-42.4,0))
        # Make face from lines
        make_face()
        # offset to make outer sketch
        offset(amount=offset_value, kind=Kind.INTERSECTION)
    # Extrude only the ring-shaped region
    extrude(amount=height)
    # Create sketch to remove from inside
    with BuildSketch() as sketch2:
        with BuildLine() as square_lines:
            l1= Line((-42.4,0),(-42.4,2.31))
            l2= Line((-42.4,2.31),(-55.8, 15.71))
            l3= Line((-55.8, 15.71),(-55.8, 55.31))
            l4= Line((-55.8, 55.31),(-26,85.11))
            l5= Line((-26,85.11),(26,85.11))
            l6= Line((26,85.11),(55.8,55.31))
            l7= Line((55.8,55.31), (55.8,15.71))
            l8= Line((55.8,15.71),(42.4,2.31))
            l9= Line((42.4,2.31),(42.4,0))
            l10= Line((42.4,0),(-42.4,0))
        # Make face from lines
        make_face()
    extrude(amount=height, mode= Mode.SUBTRACT)
#chamfer
    top_face = partt.faces().sort_by(Axis.Z)[-1]
    outer_edges = top_face.outer_wire().edges()
    chamfer(outer_edges, length=1)
#recangle remover
    with BuildSketch(Plane.XY) as remover: 
        with Locations((0,-0.75)):
            Rectangle(87.8, 1.5)
    extrude(amount=height, mode=Mode.SUBTRACT)
#mirroring
    mirror(about=Plane.XZ)
show(partt)


export_stl(partt.part , "/Users/softage/Downloads/Digital Clock/outer_rr.stl")