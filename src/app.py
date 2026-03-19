# src/app.py
import streamlit as st
import time
import numpy as np
from src.rtde_client import UR5eRTDEClient, MockUR5eRTDEClient
from src.data_models import RobotCommand

# --- Streamlit UI Configuration ---
st.set_page_config(page_title="UR5e Robot Control Interface", layout="wide")

# --- Session State Initialization ---
if 'client' not in st.session_state:
    # Use Mock client for development without a physical robot/simulator
    st.session_state.client = MockUR5eRTDEClient()
    # To use real RTDE client, uncomment below and comment above:
    # st.session_state.client = UR5eRTDEClient()

if 'is_connected' not in st.session_state:
    st.session_state.is_connected = False

if 'logging_status' not in st.session_state:
    st.session_state.logging_status = "Stopped"

# --- UI Components ---

def render_connection_status():
    """연결 상태 표시 및 연결/해제 버튼."""
    col1, col2 = st.columns([1, 3])
    with col1:
        st.subheader("Connection Status")
        if st.session_state.is_connected:
            st.success("Connected to URSim")
            if st.button("Disconnect"):
                st.session_state.client.disconnect()
                st.session_state.is_connected = False
                st.experimental_rerun()
        else:
            st.error("Disconnected")
            if st.button("Connect"):
                if st.session_state.client.connect():
                    st.session_state.is_connected = True
                    st.experimental_rerun()

def render_realtime_state():
    """실시간 로봇 상태 표시."""
    st.subheader("Real-time Robot State")
    state_placeholder = st.empty()

    while st.session_state.is_connected:
        state = st.session_state.client.get_robot_state()
        if state:
            with state_placeholder.container():
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Safety Status", state.safety_status)
                    st.metric("Is Moving", "Yes" if state.is_moving else "No")
                with col2:
                    st.metric("Timestamp", f"{state.timestamp:.2f}")
                    st.metric("TCP Pose (m, rad)", f"[{state.tcp_pose[0]:.3f}, {state.tcp_pose[1]:.3f}, {state.tcp_pose[2]:.3f}]")

                st.markdown("---")
                st.text("Joint Positions (rad):")
                st.code(f"[{state.joint_positions[0]:.3f}, {state.joint_positions[1]:.3f}, {state.joint_positions[2]:.3f}, "
                        f"{state.joint_positions[3]:.3f}, {state.joint_positions[4]:.3f}, {state.joint_positions[5]:.3f}]")
        time.sleep(0.1) # Update frequency

def render_command_input():
    """명령어 입력 탭."""
    st.subheader("Robot Command Input")
    tab1, tab2, tab3 = st.tabs(["MoveJ (Joint Space)", "MoveL (Cartesian Space)", "SpeedJ (Joint Speed)"])

    with tab1:
        st.markdown("##### MoveJ: Move to a specific joint position")
        joint_values = []
        for i in range(6):
            joint_values.append(st.slider(f"Joint {i+1} Position (rad)", -3.14, 3.14, 0.0, key=f"movej_joint_{i}"))
        speed = st.slider("Speed (rad/s)", 0.1, 1.0, 0.5, key="movej_speed")
        accel = st.slider("Acceleration (rad/s²)", 0.1, 1.0, 0.5, key="movej_accel")

        if st.button("Execute MoveJ", key="exec_movej"):
            command = RobotCommand(
                command_id=str(time.time()),
                command_type="moveJ",
                target_joint_positions=joint_values,
                speed=speed,
                acceleration=accel
            )
            st.session_state.client.send_command(command)

    with tab2:
        st.markdown("##### MoveL: Move to a specific TCP pose (Cartesian space)")
        tcp_pose = []
        col_x, col_y, col_z = st.columns(3)
        with col_x: tcp_pose.append(st.number_input("X Position (m)", -1.0, 1.0, 0.5, step=0.01, key="movel_x"))
        with col_y: tcp_pose.append(st.number_input("Y Position (m)", -1.0, 1.0, 0.0, step=0.01, key="movel_y"))
        with col_z: tcp_pose.append(st.number_input("Z Position (m)", 0.0, 1.0, 0.5, step=0.01, key="movel_z"))
        col_rx, col_ry, col_rz = st.columns(3)
        with col_rx: tcp_pose.append(st.number_input("Rx Orientation (rad)", -3.14, 3.14, 0.0, step=0.01, key="movel_rx"))
        with col_ry: tcp_pose.append(st.number_input("Ry Orientation (rad)", -3.14, 3.14, 0.0, step=0.01, key="movel_ry"))
        with col_rz: tcp_pose.append(st.number_input("Rz Orientation (rad)", -3.14, 3.14, 0.0, step=0.01, key="movel_rz"))
        speed = st.slider("Speed (m/s)", 0.1, 1.0, 0.25, key="movel_speed")
        accel = st.slider("Acceleration (m/s²)", 0.1, 1.0, 0.5, key="movel_accel")

        if st.button("Execute MoveL", key="exec_movel"):
            command = RobotCommand(
                command_id=str(time.time()),
                command_type="moveL",
                target_tcp_pose=tcp_pose,
                speed=speed,
                acceleration=accel
            )
            st.session_state.client.send_command(command)

    with tab3:
        st.markdown("##### SpeedJ: Control joint velocities continuously")
        joint_velocities = []
        for i in range(6):
            joint_velocities.append(st.slider(f"Joint {i+1} Velocity (rad/s)", -1.0, 1.0, 0.0, key=f"speedj_joint_{i}"))
        accel = st.slider("Acceleration (rad/s²)", 0.1, 1.0, 0.5, key="speedj_accel")

        if st.button("Execute SpeedJ", key="exec_speedj"):
            command = RobotCommand(
                command_id=str(time.time()),
                command_type="speedJ",
                target_joint_positions=joint_velocities, # Using target_joint_positions field for velocity vector
                acceleration=accel
            )
            st.session_state.client.send_command(command)

def render_logging_control():
    """데이터 로깅 제어."""
    st.subheader("Data Logging Control")
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.logging_status == "Stopped":
            if st.button("Start Logging"):
                st.session_state.client.start_data_logging()
                st.session_state.logging_status = "Running"
                st.experimental_rerun()
        else:
            if st.button("Stop Logging"):
                st.session_state.client.stop_logging()
                st.session_state.logging_status = "Stopped"
                st.experimental_rerun()
    with col2:
        st.info(f"Logging Status: {st.session_state.logging_status}")

# --- Main Application Layout ---
def main():
    st.title("UR5e Sim2Real Control Panel")
    st.markdown("---")

    render_connection_status()
    st.markdown("---")

    if st.session_state.is_connected:
        render_logging_control()
        st.markdown("---")
        render_command_input()
        st.markdown("---")
        render_realtime_state()
    else:
        st.warning("Please connect to the robot to proceed.")

if __name__ == "__main__":
    main()