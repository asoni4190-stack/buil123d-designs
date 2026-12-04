#102 Products

from build123d import *
from ocp_vscode import show

fl= 10.3
fw=4
fex= 1.6
cutl= 7.1
cutlt= 9.3
cutwt= 3
cuth= 0.5

with BuildPart() as part: 
    #base rectangle
    with BuildSketch() as base:
        Rectangle(fl,fw)
    extrude(amount= fex)
#cut
    with BuildSketch() as cut:
        Rectangle(cutl,fw)
        Rectangle(cutlt,cutwt)
    extrude(amount= cuth, mode=Mode.SUBTRACT)
# # #pins
#     pts = [
    points = [
    (-2.8, -4.7),
    (-2.8,  0.5),
    (-3.55,  0.1503),
    (-3.55,  3.1),
    (-1.45,  3.1),
    (-1.45,  0.1503),
    (-2.2,  0.5),
    (-2.2,  -4.7),
    ]
    points2 = [
    (0.3, -4.7),
    (-0.3, -4.7),
    (-0.3, 0.5),
    (-1.05,  0.1503),
    (-1.05,  3.1),
    (1.05,  3.1),
    (1.05,  0.1503),
    (0.3,  0.5),]
    points3 = [
    (2.2, -4.7),
    (2.2,  0.5),
    (1.45,  0.1503),
    (1.45,  3.1),
    (3.55,  3.1),
    (3.55, 0.1503),
    (2.8,  0.5),
    (2.8,  -4.7),]
    with BuildSketch(Plane.XZ) as pins:
#         # with Locations((5.99/2+0.455,0.3)):
#         #     Rectangle(0.71,0.3)
        with BuildLine() as bla:
            Polyline(*points, close=True)   
            # Polyline(*points2, close=True)  
            # Polyline(*points3, close=True)  
        make_face()              

        with BuildLine() as blb:
            # Polyline(*points, close=True)   
            Polyline(*points2, close=True)  
            # Polyline(*points3, close=True)  
        make_face()    
        with BuildLine() as blc:
            # Polyline(*points, close=True)   
            # Polyline(*points2, close=True)  
            Polyline(*points3, close=True)  
        make_face()             
    extrude(amount= 0.25, both= True)

# notch in base rectangle 
    with BuildSketch(Plane.XY.offset(fex)) as base:
        with Locations ((0,2-.25), (0,-1.75)):
            Rectangle(fl,0.5)
    extrude(amount= -0.4, mode=Mode.SUBTRACT)

    #triangular push fit feature
    trianglept=  [ (5.15, 1.6),
    (5.15, 1.2),
    (5.7, 1.2),
]

    with BuildSketch(Plane.XZ) as pushfit:
            with BuildLine() as fit:
            # Polyline(*points, close=True)   
                Polyline(*trianglept, close=True)  
            # Polyline(*points3, close=True)  
            make_face()  
    extrude(amount= 1.9/2, both= True)
    
    triangleptR=  [ (-5.15, 1.6),(-5.15, 1.2),(-5.7, 1.2),]
    with BuildSketch(Plane.XZ) as pushfit:
            with BuildLine() as fit:
            # Polyline(*points, close=True)   
                Polyline(*triangleptR, close=True)  
            # Polyline(*points3, close=True)  
            make_face()  
    extrude(amount= 1.9/2, both= True)
#upper cover base pillar+horizontal hook support
    coverbase=  [ (5.8,1.2),(5.8, 0.4),(5.6, 0.4),(5.2, 0.8),(5.2, 1.2)]
    with BuildSketch(Plane.XZ) as cov:
            with BuildLine() as base:
            # Polyline(*points, close=True)   
                Polyline(*coverbase, close=True)  
            # Polyline(*points3, close=True)  
            make_face() 
            mirror(about=Plane.YZ) 
    extrude(amount= 2,both=True)
  
#pillar1
    with BuildSketch(Plane.XY.offset(1.2)) as pillar:
         with Locations((5.8-0.3,2-0.75/2)):
              Rectangle(0.6,0.75)
         mirror(about=Plane.YZ)  
         mirror(about=Plane.XZ)            
    extrude(amount=0.65)
#longest pillar
    with BuildSketch(Plane.XY.offset(1.2+0.65)) as pillar:
         with Locations((5.8-0.30-0.025,2-0.75/2)):
              Rectangle(0.65,0.75)
         mirror(about=Plane.YZ)  
         mirror(about=Plane.XZ)    

    extrude(amount=3.55)

    #outer shell
    with BuildSketch(Plane.XY.offset(1.2+0.65)) as pillar:
        #  with Locations((5.8-0.30-0.025,2-0.75/2)):
            Rectangle(10.4,4)
            Rectangle(9.6,3, mode=Mode.SUBTRACT)
            # make_face()
                
    extrude(amount=3.55)

    with BuildSketch(Plane.XY.offset(1.2)) as bandage:
         with Locations((0,2-0.25)):
              Rectangle(9.6,0.5)
         mirror(about=Plane.XZ)
    extrude(amount= 0.65)

    with BuildSketch(Plane.XY.offset(1.2)) as sidecut:
#         # with Locations((5.99/2+0.455,0.3)):
#         #     Rectangle(0.71,0.3)
        with BuildLine() as fixing:
            Line((0.375, 2.0),   (0.375, 1.95))
            # arc: R=0.3 from (0.375,1.95) to (-0.075,1.65)
            RadiusArc((0.375, 1.95), (0.075, 1.65), radius=0.3)
            # straight line
            Line((0.075, 1.65), (-0.075, 1.65))
            # arc: R=0.3 from (-0.375,1.95) to (-0.375,2.0)  
            RadiusArc((-0.075, 1.65), (-0.375, 1.95), radius=0.3)
            Line((-0.375,1.95),(-0.375,2))
            # closing line
            Line((-0.375, 2),  (0.375, 2.0))
            # Polyline(*cut, close=True)   
            # Polyline(*points2, close=True)  
            # Polyline(*points3, close=True)  
        make_face()        
        mirror(about=Plane.XZ)
    extrude(amount=4.20, mode=Mode.SUBTRACT)
#side wall
    yaxis= 1.125+0.25/2
    with BuildSketch(Plane.XY.offset(1.65)) as wall:
         with Locations((1.25,yaxis)):
            Rectangle(6.75,0.25)
            mirror(about=Plane.ZX)
    extrude(amount= 1.95+0.25)
#pillars
    x= 0.875+1.25/2
    x2= 3.37+1.25/2
    y= 0.625/2+ 0.5
    with BuildSketch(Plane.XY.offset(1.90)) as wall:
         with Locations((-x,y),(x2,y)):
              Rectangle(1.25,0.625)
              mirror(about=Plane.ZX)
    extrude(amount= 1.95)
#top cap
    with BuildSketch(Plane.XY.offset(3.85)) as wall:
         with Locations((1.25,0)):
              Rectangle(6.75,2.75)
        
    extrude(amount= 0.65)
#top cover
    with BuildSketch(Plane.XY.offset(5.4)) as topcover:
         Rectangle(9.6,3)
         Rectangle(4.5,2.4, mode=Mode.SUBTRACT)
    extrude(amount=-0.9)
# switch lever
    with BuildSketch(Plane.XY.offset(5.4-0.9)) as topcover:
         with Locations((1.25,0)):
            Rectangle(2,2)
        #  Rectangle(4.5,2.4, mode=Mode.SUBTRACT)
    extrude(amount=2.9)

    bottom_faces = ShapeList([
    part.faces().sort_by(Axis.Z)[0],
    part.faces().sort_by(Axis.Z)[1],
    part.faces().sort_by(Axis.Z)[2],
])
    # Step 2: from that face, only edges parallel to Y axis
    y_edges = bottom_faces.edges().filter_by(Axis.Y)
    
    fillet(y_edges, radius=0.25)    
show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '102_generated.stl')