# 8033.

from build123d import *
import math

try:
    from ocp_vscode import show
    _has_ocp = True
except ImportError:
    _has_ocp = False

from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse as BFuse, BRepAlgoAPI_Cut as BCut, BRepAlgoAPI_Common as BCommon
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder as MkCyl
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from build123d.topology import Compound


# ─── Boolean Helpers ───────────────────────────────────────────────────────────

def fuse_solids(s1, s2):
    if s1 is None: return s2
    if s2 is None: return s1
    from OCP.TopAbs import TopAbs_SOLID, TopAbs_COMPOUND
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS
    try:
        op = BFuse(s1.wrapped, s2.wrapped)
        op.SetFuzzyValue(0.01)
        op.Build()
        r = op.Shape()
        if not r.IsNull():
            if r.ShapeType() == TopAbs_SOLID:
                return Solid(r)
            if r.ShapeType() == TopAbs_COMPOUND:
                exp = TopExp_Explorer(r, TopAbs_SOLID)
                solids = []
                while exp.More():
                    solids.append(Solid(TopoDS.Solid_s(exp.Current())))
                    exp.Next()
                if len(solids) == 1: return solids[0]
                if len(solids) > 1:  return Compound(solids)
    except: pass
    existing = list(s1.solids()) if isinstance(s1, Compound) else [s1]
    new_s    = list(s2.solids()) if isinstance(s2, Compound) else [s2]
    return Compound(existing + new_s)


def cut_solids(shape, tool):
    if shape is None: return None
    if tool  is None: return shape

    def _extract(raw, original):
        from OCP.TopAbs import TopAbs_SOLID
        from OCP.TopExp import TopExp_Explorer
        from OCP.TopoDS import TopoDS
        if raw.IsNull(): return original
        exp = TopExp_Explorer(raw, TopAbs_SOLID)
        solids = []
        while exp.More():
            s = Solid(TopoDS.Solid_s(exp.Current()))
            if not s.wrapped.IsNull() and len(list(s.faces())) > 0:
                solids.append(s)
            exp.Next()
        if not solids:        return original
        if len(solids) == 1:  return solids[0]
        try:
            obb = original.bounding_box()
            tol = 0.5
            kept = []
            for s in solids:
                try:
                    sbb = s.bounding_box()
                    if (sbb.min.X >= obb.min.X - tol and sbb.max.X <= obb.max.X + tol and
                        sbb.min.Y >= obb.min.Y - tol and sbb.max.Y <= obb.max.Y + tol and
                        sbb.min.Z >= obb.min.Z - tol and sbb.max.Z <= obb.max.Z + tol):
                        kept.append(s)
                except: kept.append(s)
            if len(kept) == 1: return kept[0]
            if len(kept) > 1:  return Compound(kept)
        except: pass
        return max(solids, key=lambda s: len(list(s.faces())))

    def _overlaps(a, b):
        return (
            not (a.max.X < b.min.X or a.min.X > b.max.X) and
            not (a.max.Y < b.min.Y or a.min.Y > b.max.Y) and
            not (a.max.Z < b.min.Z or a.min.Z > b.max.Z)
        )

    try:
        if isinstance(shape, Compound):
            result = []
            for solid in shape.solids():
                try:
                    if _overlaps(solid.bounding_box(), tool.bounding_box()):
                        op = BCut(solid.wrapped, tool.wrapped)
                        op.SetFuzzyValue(0.01)
                        op.Build()
                        result.append(_extract(op.Shape(), solid))
                    else:
                        result.append(solid)
                except: result.append(solid)
            return result[0] if len(result) == 1 else Compound(result)
        else:
            if _overlaps(shape.bounding_box(), tool.bounding_box()):
                op = BCut(shape.wrapped, tool.wrapped)
                op.SetFuzzyValue(0.01)
                op.Build()
                return _extract(op.Shape(), shape)
            return shape
    except: return shape


def intersect_solids(s1, s2):
    if s1 is None or s2 is None: return s1
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS
    try:
        op = BCommon(s1.wrapped, s2.wrapped)
        op.SetFuzzyValue(0.01)
        op.Build()
        r = op.Shape()
        if r is None or r.IsNull(): return s1
        exp = TopExp_Explorer(r, TopAbs_SOLID)
        solids = []
        while exp.More():
            solids.append(Solid(TopoDS.Solid_s(exp.Current())))
            exp.Next()
        if len(solids) == 1: return solids[0]
        if len(solids) > 1:  return Compound(solids)
        return s1
    except: return s1


# ─── Bore Helper ───────────────────────────────────────────────────────────────

def bore(part_ref, x, y, z, r, depth=1.6):
    """Cut a cylinder bore into part_ref.part at (x, y, z) with given radius and depth."""
    ax  = gp_Ax2(gp_Pnt(x, y, z), gp_Dir(0.0, 0.0, -1.0))
    cyl = MkCyl(ax, r, depth)
    cyl.Build()
    part_ref.part = cut_solids(part_ref.part, Solid(cyl.Shape()))


# ─── Base Sketch ───────────────────────────────────────────────────────────────

_plane = Plane(
    origin=Vector(0.0, 0.0, 0.8),
    x_dir=Vector(1.0, 0.0, 0.0),
    z_dir=Vector(0.0, 0.0, 1.0),
)

with BuildSketch(_plane) as sk:
    with BuildLine():
        Line((-50.0,  50.0), (-50.0, -50.0))
        Line((-50.0, -50.0), ( 50.0, -50.0))
        Line(( 50.0, -50.0), ( 50.0,  50.0))
        Line(( 50.0,  50.0), (-50.0,  50.0))
    _edges = list(BuildSketch._get_context().pending_edges)

_wire = Wire.combine(_edges)[0]
_wire = _wire.moved(_plane.location)
_face = Face(BRepBuilderAPI_MakeFace(_plane.wrapped, _wire.wrapped, True).Face())


# ─── Build Part ────────────────────────────────────────────────────────────────

with BuildPart() as part:

    # Extrude base
    add(Solid.extrude(_face, Vector(0.0, 0.0, 1.0) * -1.6))

    # Bores: (x, y, z, radius)
    bores = [
        (-47.5,  -47.5, 0.8, 1.5),
        (-47.5,   -2.5, 0.8, 1.5),
        (-47.5,    2.5, 0.8, 1.5),
        (-47.5,   47.5, 0.8, 1.5),
        (-46.825, -37.3,  0.8, 0.508),
        (-46.825, -34.76, 0.8, 0.508),
        (-46.825, -32.22, 0.8, 0.508),
        (-46.825, -29.68, 0.8, 0.508),
        (-46.825, -19.52, 0.8, 0.508),
        (-46.825, -16.98, 0.8, 0.508),
        (-46.825, -14.44, 0.8, 0.508),
        (-46.825, -11.9,  0.8, 0.508),
        (-46.825,  12.23, 0.8, 0.508),
        (-46.825,  14.77, 0.8, 0.508),
        (-46.825,  17.31, 0.8, 0.508),
        (-46.825,  19.85, 0.8, 0.508),
        (-46.825,  30.01, 0.8, 0.508),
        (-46.825,  32.55, 0.8, 0.508),
        (-46.825,  35.09, 0.8, 0.508),
        (-46.825,  37.63, 0.8, 0.508),
        (-41.11,   46.52, 0.8, 0.3),
        (-40.5,   -37.5,  0.8, 0.5),
        (-40.5,   -12.5,  0.8, 0.5),
        (-40.5,    12.5,  0.8, 0.5),
        (-40.5,    37.5,  0.8, 0.5),
        (-38.5,   -37.5,  0.8, 0.5),
        (-37.5,   -25.0,  0.8, 1.5),
        (-38.5,   -12.5,  0.8, 0.5),
        (-38.5,    12.5,  0.8, 0.5),
        (-37.5,    25.0,  0.8, 1.5),
        (-38.5,    37.5,  0.8, 0.5),
        (-38.57,   -3.01, 0.8, 0.3),
        (-38.57,   46.52, 0.8, 0.3),
        (-36.5,   -37.5,  0.8, 0.5),
        (-36.5,   -12.5,  0.8, 0.5),
        (-36.5,    12.5,  0.8, 0.5),
        (-36.5,    37.5,  0.8, 0.5),
        (-34.5,   -37.5,  0.8, 0.5),
        (-34.5,   -12.5,  0.8, 0.5),
        (-34.5,    12.5,  0.8, 0.5),
        (-34.5,    37.5,  0.8, 0.5),
        (-34.506, -20.79, 0.8, 0.3),
        (-34.252,   0.038,0.8, 0.3),
        (-33.49,   24.93, 0.8, 0.3),
        (-32.855, -23.203,0.8, 0.3),
        (-32.855,   4.991,0.8, 0.3),
        (-32.855,  27.343,0.8, 0.3),
        (-32.828, -36.519,0.8, 0.3),
        (-32.828, -11.519,0.8, 0.3),
        (-32.828,  13.481,0.8, 0.3),
        (-32.828,  38.481,0.8, 0.3),
        (-32.22,  -28.41, 0.8, 0.3),
        (-30.315, -22.06, 0.8, 0.3),
        (-30.315,  28.74, 0.8, 0.3),
        (-30.288, -34.487,0.8, 0.3),
        (-30.288,  -9.487,0.8, 0.3),
        (-30.288,  15.513,0.8, 0.3),
        (-30.288,  40.513,0.8, 0.3),
        (-30.188,   3.34, 0.8, 0.3),
        (-29.68,   46.52, 0.8, 0.508),
        (-28.87,  -42.38, 0.8, 0.4),
        (-28.87,  -24.6,  0.8, 0.4),
        (-28.87,    7.15, 0.8, 0.4),
        (-28.87,   24.93, 0.8, 0.4),
        (-27.14,   46.52, 0.8, 0.508),
        (-25.0,   -37.5,  0.8, 1.5),
        (-25.0,   -12.5,  0.8, 1.5),
        (-25.0,    12.5,  0.8, 1.5),
        (-25.0,    37.5,  0.8, 1.5),
        (-24.6,    46.52, 0.8, 0.508),
        (-22.87,  -42.38, 0.8, 0.4),
        (-22.87,  -24.6,  0.8, 0.4),
        (-22.87,    7.15, 0.8, 0.4),
        (-22.87,   24.93, 0.8, 0.4),
        (-22.06,   46.52, 0.8, 0.508),
        (-19.52,  -43.65, 0.8, 0.3),
        (-18.25,   22.39, 0.8, 0.3),
        (-18.25,   46.52, 0.8, 0.3),
        (-16.98,   -4.28, 0.8, 0.3),
        (-16.345, -29.274,0.8, 0.3),
        (-15.71,   46.52, 0.8, 0.3),
        (-15.5,   -37.5,  0.8, 0.5),
        (-15.5,   -12.5,  0.8, 0.5),
        (-15.5,    12.5,  0.8, 0.5),
        (-15.5,    37.5,  0.8, 0.5),
        (-14.44,   -3.01, 0.8, 0.3),
        (-14.44,   21.12, 0.8, 0.3),
        (-13.5,   -37.5,  0.8, 0.5),
        (-12.5,   -25.0,  0.8, 1.5),
        (-13.5,   -12.5,  0.8, 0.5),
        (-13.5,    12.5,  0.8, 0.5),
        (-12.5,    25.0,  0.8, 1.5),
        (-13.5,    37.5,  0.8, 0.5),
        (-11.5,   -37.5,  0.8, 0.5),
        (-11.5,   -12.5,  0.8, 0.5),
        (-11.5,    12.5,  0.8, 0.5),
        (-11.5,    37.5,  0.8, 0.5),
        ( -9.5,   -37.5,  0.8, 0.5),
        ( -9.5,   -12.5,  0.8, 0.5),
        ( -9.5,    12.5,  0.8, 0.5),
        ( -9.5,    37.5,  0.8, 0.5),
        ( -9.36,  -20.79, 0.8, 0.3),
        ( -8.852,   0.038,0.8, 0.3),
        ( -8.09,   24.93, 0.8, 0.3),
        ( -7.836, -23.203,0.8, 0.3),
        ( -7.836,   4.737,0.8, 0.3),
        ( -7.828, -36.519,0.8, 0.3),
        ( -7.828, -11.519,0.8, 0.3),
        ( -7.828,  13.481,0.8, 0.3),
        ( -7.828,  38.481,0.8, 0.3),
        ( -6.82,  -28.41, 0.8, 0.3),
        ( -6.82,    3.34, 0.8, 0.3),
        ( -6.82,   27.47, 0.8, 0.3),
        ( -5.55,   28.74, 0.8, 0.3),
        ( -5.296, -22.06, 0.8, 0.3),
        ( -5.288, -34.487,0.8, 0.3),
        ( -5.288,  -9.487,0.8, 0.3),
        ( -5.288,  15.513,0.8, 0.3),
        ( -5.288,  40.513,0.8, 0.3),
        ( -2.5,   -47.5,  0.8, 1.5),
        ( -2.5,    -2.5,  0.8, 1.5),
        ( -2.5,     2.5,  0.8, 1.5),
        ( -2.5,    47.5,  0.8, 1.5),
        ( -2.2,   -42.38, 0.8, 0.4),
        ( -2.2,   -24.6,  0.8, 0.4),
        ( -2.2,     7.15, 0.8, 0.4),
        ( -2.2,    24.93, 0.8, 0.4),
        (  2.5,   -47.5,  0.8, 1.5),
        (  2.5,    -2.5,  0.8, 1.5),
        (  2.5,     2.5,  0.8, 1.5),
        (  2.5,    47.5,  0.8, 1.5),
        (  3.8,   -42.38, 0.8, 0.4),
        (  3.8,   -24.6,  0.8, 0.4),
        (  3.8,     7.15, 0.8, 0.4),
        (  3.8,    24.93, 0.8, 0.4),
        (  5.88,  -43.12, 0.8, 0.3),
        (  6.769, -29.299,0.8, 0.3),
        (  7.15,   22.39, 0.8, 0.3),
        (  8.42,   -4.28, 0.8, 0.3),
        (  8.42,   46.52, 0.8, 0.3),
        (  9.5,   -37.5,  0.8, 0.5),
        (  9.5,   -12.5,  0.8, 0.5),
        (  9.5,    12.5,  0.8, 0.5),
        (  9.5,    37.5,  0.8, 0.5),
        ( 10.96,   -3.01, 0.8, 0.3),
        ( 10.96,   21.12, 0.8, 0.3),
        ( 10.96,   46.52, 0.8, 0.3),
        ( 11.5,   -37.5,  0.8, 0.5),
        ( 12.5,   -25.0,  0.8, 1.5),
        ( 11.5,   -12.5,  0.8, 0.5),
        ( 11.5,    12.5,  0.8, 0.5),
        ( 12.5,    25.0,  0.8, 1.5),
        ( 11.5,    37.5,  0.8, 0.5),
        ( 13.5,   -37.5,  0.8, 0.5),
        ( 13.5,   -12.5,  0.8, 0.5),
        ( 13.5,    12.5,  0.8, 0.5),
        ( 13.5,    37.5,  0.8, 0.5),
        ( 15.5,   -37.5,  0.8, 0.5),
        ( 15.5,   -12.5,  0.8, 0.5),
        ( 15.5,    12.5,  0.8, 0.5),
        ( 15.5,    37.5,  0.8, 0.5),
        ( 15.405, -20.79, 0.8, 0.3),
        ( 15.786,   0.038,0.8, 0.3),
        ( 16.04,   24.93, 0.8, 0.3),
        ( 17.172, -36.519,0.8, 0.3),
        ( 17.172, -11.519,0.8, 0.3),
        ( 17.172,  13.481,0.8, 0.3),
        ( 17.172,  38.481,0.8, 0.3),
        ( 17.183, -23.203,0.8, 0.3),
        ( 17.183,   4.61, 0.8, 0.3),
        ( 17.31,   27.47, 0.8, 0.3),
        ( 18.58,  -28.41, 0.8, 0.3),
        ( 19.712, -34.487,0.8, 0.3),
        ( 19.712,  -9.487,0.8, 0.3),
        ( 19.712,  15.513,0.8, 0.3),
        ( 19.712,  40.513,0.8, 0.3),
        ( 19.723, -22.06, 0.8, 0.3),
        ( 19.723,   3.34, 0.8, 0.3),
        ( 19.85,   28.74, 0.8, 0.3),
        ( 21.12,   46.52, 0.8, 0.508),
        ( 21.93,  -42.38, 0.8, 0.4),
        ( 21.93,  -24.6,  0.8, 0.4),
        ( 21.93,    7.15, 0.8, 0.4),
        ( 21.93,   24.93, 0.8, 0.4),
        ( 23.66,   46.52, 0.8, 0.508),
        ( 25.0,   -37.5,  0.8, 1.5),
        ( 25.0,   -12.5,  0.8, 1.5),
        ( 25.0,    12.5,  0.8, 1.5),
        ( 25.0,    37.5,  0.8, 1.5),
        ( 26.2,    46.52, 0.8, 0.508),
        ( 27.93,  -42.38, 0.8, 0.4),
        ( 27.93,  -24.6,  0.8, 0.4),
        ( 27.93,    7.15, 0.8, 0.4),
        ( 27.93,   24.93, 0.8, 0.4),
        ( 28.74,   46.52, 0.8, 0.508),
        ( 31.28,  -42.72, 0.8, 0.3),
        ( 31.28,   22.39, 0.8, 0.3),
        ( 32.296, -29.299,0.8, 0.3),
        ( 32.55,   46.52, 0.8, 0.3),
        ( 33.82,   -4.28, 0.8, 0.3),
        ( 34.5,   -37.5,  0.8, 0.5),
        ( 34.5,   -12.5,  0.8, 0.5),
        ( 34.5,    12.5,  0.8, 0.5),
        ( 34.5,    37.5,  0.8, 0.5),
        ( 35.09,   -3.01, 0.8, 0.3),
        ( 35.09,   21.12, 0.8, 0.3),
        ( 35.09,   46.52, 0.8, 0.3),
        ( 35.9,   -47.46, 0.8, 0.4),
        ( 35.9,     2.07, 0.8, 0.4),
        ( 36.5,   -37.5,  0.8, 0.5),
        ( 37.5,   -25.0,  0.8, 1.5),
        ( 36.5,   -12.5,  0.8, 0.5),
        ( 36.5,    12.5,  0.8, 0.5),
        ( 37.5,    25.0,  0.8, 1.5),
        ( 36.5,    37.5,  0.8, 0.5),
        ( 38.5,   -37.5,  0.8, 0.5),
        ( 38.5,   -12.5,  0.8, 0.5),
        ( 38.5,    12.5,  0.8, 0.5),
        ( 38.5,    37.5,  0.8, 0.5),
        ( 39.789,   0.038,0.8, 0.3),
        ( 40.17,   47.79, 0.8, 0.3),
        ( 40.5,   -37.5,  0.8, 0.5),
        ( 40.5,   -12.5,  0.8, 0.5),
        ( 40.5,    12.5,  0.8, 0.5),
        ( 40.5,    37.5,  0.8, 0.5),
        ( 40.551,  27.47, 0.8, 0.3),
        ( 40.678, -20.79, 0.8, 0.3),
        ( 41.9,   -47.46, 0.8, 0.4),
        ( 41.9,     2.07, 0.8, 0.4),
        ( 42.25,  -24.6,  0.8, 0.4),
        ( 42.172, -36.519,0.8, 0.3),
        ( 42.172, -11.519,0.8, 0.3),
        ( 42.172,  13.481,0.8, 0.3),
        ( 42.172,  38.481,0.8, 0.3),
        ( 42.35,   25.05, 0.8, 0.4),
        ( 43.98,    3.34, 0.8, 0.3),
        ( 44.615, -19.647,0.8, 0.3),
        ( 44.712, -34.487,0.8, 0.3),
        ( 44.712,  -9.487,0.8, 0.3),
        ( 44.712,  15.513,0.8, 0.3),
        ( 44.712,  40.513,0.8, 0.3),
        ( 44.742,  28.74, 0.8, 0.3),
        ( 47.5,   -47.5,  0.8, 1.5),
        ( 47.5,    -2.5,  0.8, 1.5),
        ( 47.5,     2.5,  0.8, 1.5),
        ( 47.5,    47.5,  0.8, 1.5),
        ( 48.25,  -24.6,  0.8, 0.4),
        ( 48.35,   25.05, 0.8, 0.4),
    ]

    for x, y, z, r in bores:
        bore(part, x, y, z, r)


if _has_ocp:
    show(part)

vol = part.part.volume
print(f"Volume = {vol:.2f} mm³")  
export_stl(part.part, '8033_generated.stl')