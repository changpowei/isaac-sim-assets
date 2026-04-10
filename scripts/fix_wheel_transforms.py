from pxr import Usd, UsdGeom, Gf
import omni.usd

stage = omni.usd.get_context().get_stage()

# 需要調整的 Xform → Mesh 對應
wheel_pairs = [
    ("/SMV_Forklift_B01_01/back_wheel",
     "/SMV_Forklift_B01_01/back_wheel/SM_Forklift_BackWheel_B01_01"),
    ("/SMV_Forklift_B01_01/back_wheel_swivel",
     "/SMV_Forklift_B01_01/back_wheel_swivel/SM_Forklift_BackWheelbase_B01_01"),
    ("/SMV_Forklift_B01_01/roller_front_left",
     "/SMV_Forklift_B01_01/roller_front_left/SM_Forklift_LeadWheelsFrontLeft_B01_01"),
    ("/SMV_Forklift_B01_01/roller_front_right",
     "/SMV_Forklift_B01_01/roller_front_right/SM_Forklift_LeadWheelsFrontRight_B01_01"),
    ("/SMV_Forklift_B01_01/roller_back_left",
     "/SMV_Forklift_B01_01/roller_back_left/SM_Forklift_LeadWheelsBackLeft_B01_01"),
    ("/SMV_Forklift_B01_01/roller_back_right",
     "/SMV_Forklift_B01_01/roller_back_right/SM_Forklift_LeadWheelsBackRight_B01_01"),
]


def get_xform_op(xformable, op_name):
    for op in xformable.GetOrderedXformOps():
        if op.GetOpName() == op_name:
            return op
    return None


for xform_path, mesh_path in wheel_pairs:
    xform_prim = stage.GetPrimAtPath(xform_path)
    mesh_prim = stage.GetPrimAtPath(mesh_path)

    mesh_xformable = UsdGeom.Xformable(mesh_prim)
    xform_xformable = UsdGeom.Xformable(xform_prim)

    # 讀取 mesh 的 translate 和 translate:pivot
    translate_op = get_xform_op(mesh_xformable, "xformOp:translate")
    pivot_op = get_xform_op(mesh_xformable, "xformOp:translate:pivot")

    if not translate_op or not pivot_op:
        print(f"SKIP {mesh_path}: missing translate or pivot")
        continue

    mesh_translate = Gf.Vec3d(translate_op.Get())
    mesh_pivot = Gf.Vec3d(pivot_op.Get())

    # 計算新值
    # Xform Translate = mesh Translate + mesh Translate:pivot
    new_xform_translate = mesh_translate + mesh_pivot
    # Mesh Translate = -(mesh Translate:pivot)
    new_mesh_translate = -mesh_pivot

    # 設定 Xform 的 translate
    xform_translate_op = get_xform_op(xform_xformable, "xformOp:translate")
    if xform_translate_op:
        xform_translate_op.Set(new_xform_translate)
    else:
        xform_xformable.AddTranslateOp().Set(new_xform_translate)

    # 設定 Mesh 的 translate
    translate_op.Set(new_mesh_translate)

    print(f"Fixed: {xform_path}")
    print(f"  Xform Translate: (0,0,0) -> ({new_xform_translate[0]:.4f}, {new_xform_translate[1]:.4f}, {new_xform_translate[2]:.4f})")
    print(f"  Mesh  Translate: ({mesh_translate[0]:.4f}, {mesh_translate[1]:.4f}, {mesh_translate[2]:.4f}) -> ({new_mesh_translate[0]:.4f}, {new_mesh_translate[1]:.4f}, {new_mesh_translate[2]:.4f})")
    print()

print("Done!")
