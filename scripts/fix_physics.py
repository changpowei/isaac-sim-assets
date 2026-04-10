from pxr import UsdPhysics, Usd
import omni.usd

stage = omni.usd.get_context().get_stage()

# 1. 移除形狀上多餘的 Rigid Body（只保留 Xform 上的）
shapes = ["/mock_robot/body/body", "/mock_robot/wheel_left/wheel_left", "/mock_robot/wheel_right/wheel_right"]
for path in shapes:
    prim = stage.GetPrimAtPath(path)
    if prim.HasAPI(UsdPhysics.RigidBodyAPI):
        prim.RemoveAPI(UsdPhysics.RigidBodyAPI)
        print(f"Removed Rigid Body from shape: {path}")

# 2. 檢查 Joint 的 body0 / body1 設定
joints_scope = stage.GetPrimAtPath("/mock_robot/Joints")
if joints_scope:
    for joint_prim in joints_scope.GetChildren():
        joint = UsdPhysics.Joint(joint_prim)
        if joint:
            body0 = joint.GetBody0Rel().GetTargets()
            body1 = joint.GetBody1Rel().GetTargets()
            print(f"\nJoint: {joint_prim.GetPath()}")
            print(f"  Body0: {body0}")
            print(f"  Body1: {body1}")

# 3. 顯示目前 Articulation Root 位置
for path in ["/mock_robot", "/mock_robot/body"]:
    prim = stage.GetPrimAtPath(path)
    has_art = prim.HasAPI(UsdPhysics.ArticulationRootAPI)
    has_rb = prim.HasAPI(UsdPhysics.RigidBodyAPI)
    print(f"\n{path}: ArticulationRoot={has_art}, RigidBody={has_rb}")

print("\nDone! Check joint body references above.")
