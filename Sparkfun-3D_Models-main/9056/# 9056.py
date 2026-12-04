# 9056 
from build123d import *
from ocp_vscode import show

with BuildPart() as part:
    with BuildSketch(Plane.XZ.offset(0.1118)) as sk:
        with BuildLine():
            Polyline(
                ( 8.89,  20.32),
                ( 8.89, -20.32),
                (-8.89, -20.32),
                (-8.89,  20.32),
                close=True
            )
        make_face()
    extrude(amount=1.575)

    with BuildSketch(Plane.XZ.offset(0.1118)) as sk:
        with BuildLine():
            Polyline(
                (-4.2799, -1.905),
                (-4.2799,  1.905),
                ( 4.2799,  1.905),
                ( 4.2799, -1.905),
                close=True
            )
        make_face()
    extrude(amount=-1.351)



    with BuildSketch(Plane.XZ.offset(0.1118)) as sk:
        with Locations(
            ( 7.62,  8.89),
            ( 7.62,  6.35),
            ( 7.62,  3.81),
            ( 7.62,  1.27),
            ( 7.62, -1.27),
            ( 7.62, -3.81),
            ( 7.62, -6.35),
            ( 7.62, -8.89),
            (-7.62, -19.05),
            (-7.62, -16.51),
            (-7.62, -13.97),
            (-7.62, -11.43),
            (-7.62,  -8.89),
            (-7.62,  -6.35),
            (-7.62,  -3.81),
            (-7.62,  -1.27),
            (-7.62,   1.27),
            (-7.62,   3.81),
            (-7.62,   6.35),
            (-7.62,   8.89),
            (-7.62,  11.43),
            (-7.62,  13.97),
            (-7.62,  16.51),
            (-7.62,  19.05),
        ):
            Circle(0.381)
    extrude(amount=1.575, mode=Mode.SUBTRACT)
show(part)
vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  