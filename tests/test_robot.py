import time

# ===== SIMULARE STRUCTURI KORTEX =====

class FakePose:
    def __init__(self, x=0.4, y=0.0, z=0.3):
        self.x = x
        self.y = y
        self.z = z


class FakeBaseClient:

    def __init__(self):
        self.pose = FakePose()

    def MoveToHomePosition(self):
        print(">> Moving to HOME (simulated)")
        self.pose = FakePose(0.4, 0.0, 0.3)

    def GetMeasuredCartesianPose(self):
        return self.pose

    def ExecuteAction(self, action):
        target = action["target_pose"]

        self.pose.x = target["x"]
        self.pose.y = target["y"]
        self.pose.z = target["z"]

        print(f">> Moving to: X={self.pose.x:.3f} "
              f"Y={self.pose.y:.3f} "
              f"Z={self.pose.z:.3f}")


# ===== CONFIG =====
STEP = 0.02


# ===== LOGICA (adaptata pentru simulare) =====

def move_home(base):
    base.MoveToHomePosition()
    time.sleep(1)


def get_current_pose(base):
    feedback = base.GetMeasuredCartesianPose()
    return feedback.x, feedback.y, feedback.z


def move_cartesian(base, dx=0, dy=0, dz=0):

    current_x, current_y, current_z = get_current_pose(base)

    target_x = current_x + dx
    target_y = current_y + dy
    target_z = current_z + dz

    # Limite
    target_x = max(0.2, min(0.6, target_x))
    target_y = max(-0.3, min(0.3, target_y))
    target_z = max(0.1, min(0.5, target_z))

    action = {
        "target_pose": {
            "x": target_x,
            "y": target_y,
            "z": target_z
        }
    }

    base.ExecuteAction(action)
    time.sleep(0.5)


def execute_command(base, command):

    if command == "UP":
        move_cartesian(base, dz=STEP)

    elif command == "DOWN":
        move_cartesian(base, dz=-STEP)

    elif command == "LEFT":
        move_cartesian(base, dx=-STEP)

    elif command == "RIGHT":
        move_cartesian(base, dx=STEP)

    else:
        print("Unknown command")


# ===== MAIN =====

if __name__ == "__main__":

    base = FakeBaseClient()

    move_home(base)

    while True:
        cmd = input("Command (UP/DOWN/LEFT/RIGHT): ")
        execute_command(base, cmd.strip().upper())