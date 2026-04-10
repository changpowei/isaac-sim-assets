from pxr import Usd, UsdGeom, Gf
import omni.usd

stage = omni.usd.get_context().get_stage()

def find_wheel_prims(root):
    """找出所有名稱含 wheel 的 prim 及其子物件"""
    results = []
    for prim in Usd.PrimRange(root):
        name = prim.GetName().lower()
        if "wheel" in name:
            results.append(prim)
    return results

root = stage.GetPseudoRoot()
wheel_prims = find_wheel_prims(root)

print(f"Found {len(wheel_prims)} wheel-related prims:\n")

for prim in wheel_prims:
    prim_type = prim.GetTypeName()
    path = prim.GetPath()

    # 讀取 translate
    xformable = UsdGeom.Xformable(prim)
    translate = None
    pivot = None

    for op in xformable.GetOrderedXformOps():
        op_name = op.GetOpName()
        if op_name == "xformOp:translate":
            translate = op.Get()
        elif op_name == "xformOp:translate:pivot":
            pivot = op.Get()

    print(f"  {path} ({prim_type})")
    print(f"    Translate:       {translate}")
    print(f"    Translate:pivot: {pivot}")
    print()
