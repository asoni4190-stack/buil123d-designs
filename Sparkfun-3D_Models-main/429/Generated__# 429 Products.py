# 429 Products 
from build123d import *
from ocp_vscode import show
y= 12.5

with BuildPart() as part:
    with BuildSketch() as rect:

        RectangleRounded(30.81,12.5, radius=1.505)
    extrude(amount= 12.4)
#
    with BuildSketch(Plane.XY.offset(2.6) ) as cutf:
        with Locations((0,y/2-1.2+1.2/2)):
            Rectangle(30.81,1.2)
 
    extrude(amount= 12.4, mode=Mode.SUBTRACT)
#
    with BuildSketch(Plane.XY.offset(4)) as sk:
        with BuildLine():
            Line((15.5,  -3.25), (9.1,   -3.25))                  # bottom
            Line((9.1,   -3.25), (9.1,    3.55))                   # left rise
            RadiusArc((9.1,  3.55), (7.6,  5.05), radius=-1.5)     # arc
            Line((7.6,    5.05), (15.5,   5.05))                   # top
            Line((15.5,   5.05), (15.5,  -3.25))                # closing line
        make_face()
        mirror(about=Plane.YZ)
    extrude(amount=8.5, mode=Mode.SUBTRACT)
#
    with BuildSketch() as rect:
        with Locations((12.5,0)):
            Circle(1.422)
            mirror(about=Plane.YZ)
    extrude(amount= 5, mode=Mode.SUBTRACT)
#cut in back bottom
    with BuildSketch(Plane.XY.offset(12.4)) as rect:
        with BuildLine():
            Polyline((7.5,  -6.25),
                (7.5,   0.0),
                (-7.5,  0.0),
                (-7.5, -6.25), close=True)
        make_face()
    extrude(amount=-6.6, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XZ.offset(0)) as sk:
        with BuildLine():
            Polyline((7.5,    12.039),
                    (6.5258, 13.2),
                    (-6.5258, 13.2),
                    (-7.5,   12.039),
                    (-7.5,   7.1643),
                    (-5.5515, 5.8),
                    (5.5515,  5.8),
                    (7.5,    7.1643), close=True)
        make_face()
    extrude(amount=6.25)
# lower pins 
    with BuildSketch(Plane.XZ.offset(12.5/2)) as pins:
        with Locations((5.54,10.94),(2.77,10.94),
                       (0,10.94),(-2.77,10.94),
                       (-5.54,10.94), (4.15,8.1), 
                       (1.38,8.1), (-1.38,8.1), 
                       (-4.15,8.1)):
            Circle(0.3)
            
    extrude(amount=3.2)
# Chamfer pin tip edges (end of pins at max Y)
    min_y = part.faces().sort_by(Axis.Y)[0].center().Y
    bottom_faces = ShapeList([
        f for f in part.faces()
        if abs(f.center().Y - min_y) < 0.05
    ])
    bottom_edges = ShapeList([e for f in bottom_faces for e in f.edges()])
    chamfer(bottom_edges, length=0.15)
# plug base
    with BuildSketch(Plane.XY.offset(0)) as sk:
        Trapezoid(17.255, 7.9, 100)
        fillet(sk.vertices(), radius=2.46)
    extrude(amount=-6)  # raised text 
#plug face cut
    with BuildSketch(Plane.XY.offset(-6)) as sk:
        Trapezoid(17.255, 7.9, 100)
        fillet(sk.vertices(), radius=2.46)
        offset(amount=-0.5)
    extrude(amount=0.25, mode= Mode.SUBTRACT)  
# fillet 
    # bottom_face = part.faces().sort_by(Axis.Z)[0]
    # fillet(bottom_face.edges(), radius=0.15)
    # fillet only the outer perimeter edges at the wall level
    outer_edges = part.edges().filter_by(GeomType.LINE).sort_by(Axis.Z)[0:4]
    fillet(outer_edges, radius=0.49999)
#pin holes
    with BuildSketch(Plane.XY.offset(-6)) as holes:
       with Locations((5.54,1.42),(2.77,1.42),(0,1.42),(-2.77,1.42),(-5.54,1.42), (4.15,-1.42), (1.38,-1.42), (-1.38,-1.42), (-4.15,-1.42)):
            Circle(0.3)
    extrude(amount=3.2, mode=Mode.SUBTRACT)
# top pin 
    with BuildSketch(Plane.XY.offset(9.25)) as sk:
        with BuildLine():
            Line((13.25, -6.25), (14.0, -6.2467))
            Line((14.0, -6.2467), (14.0, -7.75))
            Line((14.0, -7.75), (14.1697, -7.8203))
            RadiusArc((14.1697, -7.8203), (14.3591, -8.2776), radius=0.35)
            Line((14.3591, -8.2776), (13.6968, -9.8768))
            RadiusArc((13.6968, -9.8768), (13.4375, -10.05), radius=0.2854)
            Line((13.4375, -10.05), (13.25, -10.05))
            Line((13.25, -10.05), (13.25, -6.25))  # closing line
        make_face()
        mirror(about=Plane.YZ.offset(12.5))
        mirror(about=Plane.YZ)
    extrude(amount=0.5)
show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '429_generated.stl')