# 8635 Products 
from build123d import*
from ocp_vscode import show

with BuildPart() as part:
    with BuildSketch() as bs_cir:
        Circle(4.85)
    extrude(amount= 4.6)

    fillet(part.faces().sort_by(Axis.Z)[-1].outer_wire().edges(), radius=0.1)
    # fillet bottom outer edge
    fillet(part.faces().sort_by(Axis.Z)[0].outer_wire().edges(), radius=0.1)
    #
    with BuildSketch(Plane.XY.offset(4.6)) as bs_cir:
        Circle(4.75)
    extrude(amount= 0.1)
#
    with BuildSketch() as bs_cir:
        Circle(4)
    extrude(amount= 0.1, mode= Mode.SUBTRACT)    
    #pins
    with BuildSketch(Plane.XY.offset(0.1)) as bs_cir:
        with Locations((-2,1.27),(-2,-1.27)):
            Circle(0.2)
    extrude(amount= -4.5)

    fillet(part.faces().sort_by(Axis.Z)[0].edges(), radius=0.05)

    fillet(part.faces().sort_by(Axis.Z)[1].edges(), radius=0.05)

    fillet(part.faces().sort_by(Axis.Z)[-1].edges(), radius=0.05)

show(part)    
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '8635_generated.stl')