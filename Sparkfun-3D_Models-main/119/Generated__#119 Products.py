#119 Products

from build123d import *
from ocp_vscode import show


h1= 3.3
h2= 8.6
h3= 1.3
total_h= 13.2
with BuildPart() as part: 
    #base rectangle
    with BuildSketch() as base:
        Rectangle(11,9)
    extrude(amount= h1) #11.9 Earlier
#2nd rectangle
    with BuildSketch(Plane.XY.offset(h1)) as base:
        with Locations((-2.3,0)):###Rectify
            Rectangle(6.4,9)
    extrude(amount= h2)
#3rd rtectangle
    with BuildSketch(Plane.XY.offset(h1+h2)) as base:
        with Locations((-2.3,0)):###Rectify
            Rectangle(6.4,7.8)
    extrude(amount= h3)
#cylinder   
    with BuildSketch () as cy:
        with Locations ((0.9,0)):
            Circle(3.9)
            # Circle(3.15, mode= Mode.SUBTRACT)
    extrude(amount=total_h)
    #cut     
    upper_block= total_h-3.85
    with BuildSketch () as cy:
        with Locations ((0.9,0)):
            Circle(3.15)
            # Circle(3.15, mode= Mode.SUBTRACT)
    extrude(amount=upper_block, mode= Mode.SUBTRACT)
# small ring
    with BuildSketch (Plane.XY.offset(upper_block)) as cy:
        with Locations ((0.9,0)):
            Circle(1.5)
            # Circle(3.15, mode= Mode.SUBTRACT)
    extrude(amount=-0.1)
# pole

    with BuildSketch (Plane.XY.offset(upper_block-0.1)) as cy:
        with Locations ((0.9,0)):
            Circle(1)
            # Circle(3.15, mode= Mode.SUBTRACT)
    extrude(amount=-7.25-1)
    # fillet on knob is remaining, will apply in last after all faces are defiend.
#plugs
    top_R= 2.15
    top_rs= 1
    plug_t= 0.5
    with BuildSketch (Plane.XY.offset(total_h)) as top:
        with Locations ((0.9,0)):
            Circle(top_R)
            Circle(top_rs, mode= Mode.SUBTRACT)
    extrude(amount=plug_t)
                      
# Plug 1 , 3 mm wide 
    # points = [
    # (0.6403, 1.5),
    # (7.6, 1.5),
    # ('R', 1.5, 7.6, -1.5),  # R in mm | arc start: prev point | arc end: this point
    # (0.6403, -1.5),]
    with BuildSketch(Plane.XY.offset(total_h)) as plug1:
        with BuildLine() as firt_plug:
            Line((-0.6403, 1.5),   (-7.6, 1.5))

            RadiusArc((-7.6, 1.5), (-7.6, -1.5), radius=-1.5)
            # straight line
            Line((-7.6, -1.5), (-0.6403, -1.5))
            Line((-0.6403, -1.5),(-0.6403, 1.5))
        make_face()        
#plug 2 ,2 mm wide
    # points = [
    # (5.5, 1.25),
    # (7.85, 1.25),
    # ('R', 1.25, 7.85, -1.25, 7.5),  # R in mm | arc start: prev point | arc end: this point
    # (5.5, -1.25),]
    with BuildSketch(Plane.XY.offset(7.2)) as plug2:
        with BuildLine() as sec_plug:
            Line((-5.5, 1.25),   (-7.85, 1.25))

            RadiusArc((-7.85, 1.25), (-7.85, -1.25), radius=-1.25)
            # straight line
            Line((-7.85, -1.25), (-5.5, -1.25))
            Line((-5.5, -1.25),(-5.5, 1.25))
        make_face()   
    extrude(amount=0.5)
#hole in plug 
    with BuildSketch (Plane.XY.offset(total_h+0.5)) as cy:
        with Locations ((-7.6,0)):
            Circle(0.625)
            # Circle(3.15, mode= Mode.SUBTRACT)
    extrude(amount=-10 , mode=Mode.SUBTRACT)
    # #plug 3 
    # points = [
    # (0.6478, 0.0),
    # (1.1478, 0.0),
    # (1.1478, -4.35),
    # ('R', 0.2, 1.3478, -4.55),  # R in mm | arc start: prev point | arc end: this point
    # (7.85, -4.55),
    # (7.85, -5.05),
    # (1.3478, -5.05),
    # ('R', 0.7, 0.6478, -4.35),]  # R in mm | arc start: prev point | arc end: this point]

    with BuildSketch(Plane.XY.offset(9.35)) as plug3:
        with BuildLine() as trd_plug:
            Line((-0.6478, 0.0),  (-1.1478, 0.0))
            Line((-1.1478, 0.0),  (-1.1478, 4.35))
#inner arc
            RadiusArc((-1.1478, 4.35), (-1.3478, 4.55), radius=-0.2)
            # straight line
            Line((-1.3478, 4.55), (-7.85, 4.55))
            Line((-7.85, 4.55), (-7.85, 5.05))
            Line((-7.85, 5.05), (-1.3478, 5.05))
#outer arc
            RadiusArc((-1.3478, 5.05), (-0.6478, 4.35), radius=0.7)
            # straight line
            Line((-0.6478, 4.35), (-0.6478, 0.0))
        make_face()   
    extrude(amount=2.5)

#curve in 3rd plug
    with BuildSketch(Plane.XZ.offset(-5.05)) as plug2:
        with BuildLine() as sec_plug:
            Line((-7.85, 9.35),   (-7.85, 11.85))
            RadiusArc((-7.85, 11.85), (-7.85, 9.35), radius=-1.25)
            # # straight line
            # Line((-7.85, -1.25), (-5.5, -1.25))
            # Line((-5.5, -1.25),(-5.5, 1.25))
        make_face()   
    extrude(amount=0.5)
#hole in plug 
    with BuildSketch (Plane.XZ.offset(-5.05)) as cy:
        with Locations ((-7.850,10.60)):
            Circle(0.625)
            # Circle(3.15, mode= Mode.SUBTRACT)
    extrude(amount=0.5 , mode=Mode.SUBTRACT)


    with BuildSketch(Plane.XZ.offset(0)) as plug3:
        with BuildLine() as trd_plug:
        # Initial line down to start
            Line((-2.25, 1.3471), (-2.25, 1.1471))
            # 1: R=1.1039 | start=(2.25, 1.1471) → end=(1.7426, 1.2284)
            RadiusArc((-2.25, 1.1471), (-1.7426, 1.2284), radius=-1.1039)
            # 2: R=2.0119 | start=(1.7426, 1.2284) → end=(0.7589, 2.6163)
            RadiusArc((-1.7426, 1.2284), (-0.7589, 2.6163), radius=-2.0119)
            # 3: R=3.5818 | start=(0.7589, 2.6163) → end=(0.7092, 4.1631)
            RadiusArc((-0.7589, 2.6163), (-0.7092, 4.1631), radius=-3.5818)
            # 4: R=3.274 | start=(0.7092, 4.1631) → end=(1.2991, 5.509)
            RadiusArc((-0.7092, 4.1631), (-1.2991, 5.509), radius=-3.274)
            # 5: R=1.6613 | start=(1.2991, 5.509) → end=(1.5513, 6.9972)
            RadiusArc((-1.2991, 5.509), (-1.5513, 6.9972), radius=1.6613)
            # 6: R=7.5007 | start=(1.5513, 6.9972) → end=(1.3477, 7.7999)
            RadiusArc((-1.5513, 6.9972), (-1.3477, 7.7999), radius=-7.5007)
            # 7: R=16.591 | start=(1.3477, 7.7999) → end=(1.06, 9.35)
            RadiusArc((-1.3477, 7.7999), (-1.06, 9.35), radius=-16.591)
            # Straight line: (1.06, 9.35) → (1.258, -3.0, 9.3783) 
            # Note: this is a 3D point, on XZ plane → (1.258, 9.3783)
            Line((-1.06, 9.35), (-1.258, 9.3783))
            # 8: R=16.3128 | start=(1.258, 9.3783) → end=(1.544, 7.8383)
            RadiusArc((-1.258, 9.3783), (-1.544, 7.8383), radius=16.3128)
            # 9: R=7.3007 | start=(1.544, 7.8383) → end=(1.7422, 7.057)
            RadiusArc((-1.544, 7.8383), (-1.7422, 7.057), radius=7.3007)
            # 10: R=1.8613 | start=(1.7422, 7.057) → end=(1.4596, 5.3897)
            RadiusArc((-1.7422, 7.057), (-1.4596, 5.3897), radius=-1.8613)
            # 11: R=3.074 | start=(1.4596, 5.3897) → end=(0.9057, 4.126)
            RadiusArc((-1.4596, 5.3897), (-0.9057, 4.126), radius=3.074)
            # 12: R=3.375 | start=(0.9057, 4.126) → end=(0.9693, 2.6304)
            RadiusArc((-0.9057, 4.126), (-0.9693, 2.6304), radius=3.375)
            # 13: R=1.8316 | start=(0.9693, 2.6304) → end=(1.8021, 1.4332)
            RadiusArc((-0.9693, 2.6304), (-1.8021, 1.4332), radius=1.8316)
            # 14: R=0.9041 | start=(1.8021, 1.4332) → end=(2.2398, 1.3468)
            RadiusArc((-1.8021, 1.4332), (-2.2398, 1.3468), radius=0.9041)
            # Closing line back to start
            Line((-2.2398, 1.3468), (-2.25, 1.3471))
        make_face()

    extrude(amount=3, both=True)

# verticle
    outer_face = part.faces().sort_by(Axis.X)[-1]  # outermost face on X axis
    vertical_edges = outer_face.edges().filter_by(Axis.Z)
    fillet(vertical_edges , radius=0.10)
# horizontal
    bottom_face = part.faces().sort_by(Axis.Z)[0]
    outer_edges = ShapeList(bottom_face.outer_wire().edges())
    fillet(outer_edges, radius=0.10)
# pole

    # 
    fillet(part.faces()[58].edges(), radius=1)

show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '119_generated.stl')