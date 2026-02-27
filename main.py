
import time

from kortex_api.TCPTransport import TCPTransport
from kortex_api.RouterClient import RouterClient
from kortex_api.SessionManager import SessionManager
from kortex_api.autogen.client_stubs.BaseClientRpc import BaseClient
from kortex_api.autogen.messages import Base_pb2, Session_pb2

# === CONFIGURARE ===
ROBOT_IP = "192.168.1.10"   # Schimbam cu IP.ul robotului
USERNAME = "admin"
PASSWORD = "admin"    
STEP = 0.02  # 2 cm per comanda

# === CONECTARE ===
def create_connection():
    transport = TCPTransport()
    transport.connect(ROBOT_IP, 10000)

    router = RouterClient(transport)
    session_manager = SessionManager(router)

    session_info = Session_pb2.CreateSessionInfo()
    session_info.username = USERNAME
    session_info.password = PASSWORD
    session_info.session_inactivity_timeout = 60000
    session_info.connection_inactivity_timeout = 2000

    session_manager.CreateSession(session_info)
    base = BaseClient(router)

    return transport, session_manager, base


# === MERGE IN POZITIA HOME ===
def move_home(base):
    print("Moving to Home position...")
    base.MoveToHomePosition()
    time.sleep(5)


# === CITESTE POZITIA CURENTA ===
def get_current_pose(base):
    feedback = base.GetMeasuredCartesianPose()
    return feedback.x, feedback.y, feedback.z


# === MISCARE CARTESIAN ===
def move_cartesian(base, dx=0, dy=0, dz=0):
    current_x, current_y, current_z = get_current_pose(base)

    target_x = current_x + dx
    target_y = current_y + dy
    target_z = current_z + dz

    # Limite de siguranta 
    target_x = max(0.2, min(0.6, target_x))
    target_y = max(-0.3, min(0.3, target_y))
    target_z = max(0.1, min(0.5, target_z))

    action = Base_pb2.Action()
    action.name = "EEG Move"

    pose = action.reach_pose.target_pose
    pose.x = target_x
    pose.y = target_y
    pose.z = target_z
    pose.theta_x = 180
    pose.theta_y = 0
    pose.theta_z = 90

    base.ExecuteAction(action)
    time.sleep(1)


# === EXECUTA COMANDA ===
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


# === MAIN ===
if __name__ == "__main__":

    transport, session_manager, base = create_connection()

    try:
        move_home(base)

        while True:
            # Modificam cand scriptul pentru EEG este gata
            cmd = input("Command (UP/DOWN/LEFT/RIGHT): ")
            execute_command(base, cmd.strip().upper())

    except KeyboardInterrupt:
        print("Stopping...")

    finally:
        session_manager.CloseSession()
        transport.disconnect()