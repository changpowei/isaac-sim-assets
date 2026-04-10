from pxr import UsdPhysics
import omni.usd

stage = omni.usd.get_context().get_stage()

# 修正 Joint 的 body 引用：從形狀改為 Xform
fixes = {
    "/mock_robot/Joints/wheel_joint_left": {
        "body0": "/mock_robot/body",
        "body1": "/mock_robot/wheel_left",
    },
    "/mock_robot/Joints/wheel_joint_right": {
        "body0": "/mock_robot/body",
        "body1": "/mock_robot/wheel_right",
    },
}

for joint_path, bodies in fixes.items():
    joint_prim = stage.GetPrimAtPath(joint_path)
    joint = UsdPhysics.Joint(joint_prim)

    joint.GetBody0Rel().SetTargets([bodies["body0"]])
    joint.GetBody1Rel().SetTargets([bodies["body1"]])
    print(f"Fixed {joint_path}")
    print(f"  Body0 -> {bodies['body0']}")
    print(f"  Body1 -> {bodies['body1']}")

print("\nDone! Press Play to test.")
