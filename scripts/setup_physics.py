from pxr import UsdPhysics
import omni.usd

stage = omni.usd.get_context().get_stage()

# 1. 為 link Xform 加上 Rigid Body API
for path in ["/mock_robot/body", "/mock_robot/wheel_left", "/mock_robot/wheel_right"]:
    prim = stage.GetPrimAtPath(path)
    if not prim.HasAPI(UsdPhysics.RigidBodyAPI):
        UsdPhysics.RigidBodyAPI.Apply(prim)
        print(f"Rigid Body added to {path}")
    else:
        print(f"Rigid Body already exists on {path}")

# 2. 為形狀加上 Collision API
for path in ["/mock_robot/body/body", "/mock_robot/wheel_left/wheel_left", "/mock_robot/wheel_right/wheel_right"]:
    prim = stage.GetPrimAtPath(path)
    if not prim.HasAPI(UsdPhysics.CollisionAPI):
        UsdPhysics.CollisionAPI.Apply(prim)
        print(f"Collision added to {path}")
    else:
        print(f"Collision already exists on {path}")

# 3. 將 Articulation Root 設在 body（根 link）而非 mock_robot
# 先移除 mock_robot 上的（如果有的話）
robot_prim = stage.GetPrimAtPath("/mock_robot")
if robot_prim.HasAPI(UsdPhysics.ArticulationRootAPI):
    robot_prim.RemoveAPI(UsdPhysics.ArticulationRootAPI)
    print("Removed Articulation Root from /mock_robot")

body_prim = stage.GetPrimAtPath("/mock_robot/body")
if not body_prim.HasAPI(UsdPhysics.ArticulationRootAPI):
    UsdPhysics.ArticulationRootAPI.Apply(body_prim)
    print("Articulation Root added to /mock_robot/body")
else:
    print("Articulation Root already exists on /mock_robot/body")

print("\nDone! Press Play to test.")
