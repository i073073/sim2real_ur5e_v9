# src/rtde_client.py
import rtde_receive
import rtde_control
import time
import threading
import csv
import os
from typing import List, Optional
from src.data_models import RobotState, RobotCommand

# --- Configuration ---
ROBOT_IP = "127.0.0.1"  # URSim IP address
RTDE_PORT = 30004
LOG_FILE_PATH = "data/joint_log.csv"
LOG_FREQUENCY_HZ = 10  # 10Hz logging requirement

class UR5eRTDEClient:
    """
    UR5e 로봇과의 RTDE 통신을 관리하는 클라이언트 클래스.
    실시간 데이터 수신, 명령어 전송, 10Hz 관절값 로깅 기능을 제공합니다.
    """
    def __init__(self, robot_ip: str = ROBOT_IP):
        self.robot_ip = robot_ip
        self.rtde_r = None
        self.rtde_c = None
        self.is_connected = False
        self.is_logging = False
        self.logging_thread = None
        self.current_state = RobotState(
            timestamp=0.0,
            joint_positions=[0.0] * 6,
            joint_velocities=[0.0] * 6,
            tcp_pose=[0.0] * 6,
            safety_status="disconnected",
            is_moving=False
        )

    def connect(self) -> bool:
        """URSim RTDE 서버에 연결을 시도합니다."""
        try:
            print(f"Attempting to connect to URSim at {self.robot_ip}:{RTDE_PORT}...")
            self.rtde_r = rtde_receive.RTDEReceiveClient(self.robot_ip, RTDE_PORT)
            self.rtde_c = rtde_control.RTDEControlClient(self.robot_ip, RTDE_PORT)
            self.rtde_r.connect()
            self.rtde_c.connect()
            self.is_connected = True
            print("Successfully connected to URSim.")
            return True
        except Exception as e:
            print(f"Failed to connect to URSim: {e}")
            self.is_connected = False
            return False

    def disconnect(self):
        """RTDE 연결을 종료합니다."""
        if self.is_connected:
            self.stop_logging()
            self.rtde_r.disconnect()
            self.rtde_c.disconnect()
            self.is_connected = False
            print("Disconnected from URSim.")

    def start_data_logging(self):
        """10Hz 주기로 관절값 로깅을 시작합니다."""
        if not self.is_connected:
            print("Cannot start logging: Not connected to URSim.")
            return

        if self.is_logging:
            print("Logging already running.")
            return

        self.is_logging = True
        self.logging_thread = threading.Thread(target=self._logging_loop)
        self.logging_thread.daemon = True
        self.logging_thread.start()
        print(f"Started 10Hz joint position logging to {LOG_FILE_PATH}")

    def stop_logging(self):
        """관절값 로깅을 중지합니다."""
        if self.is_logging:
            self.is_logging = False
            self.logging_thread.join()
            print("Stopped logging.")

    def _logging_loop(self):
        """로깅 스레드의 메인 루프."""
        # CSV 파일 초기화
        with open(LOG_FILE_PATH, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "joint_0", "joint_1", "joint_2", "joint_3", "joint_4", "joint_5"])

        while self.is_logging:
            start_time = time.time()
            # 현재 로봇 상태를 가져와서 로깅
            state = self.get_robot_state()
            if state:
                log_data = [state.timestamp] + state.joint_positions
                with open(LOG_FILE_PATH, 'a', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(log_data)

            # 10Hz 주기를 맞추기 위한 지연
            elapsed_time = time.time() - start_time
            sleep_time = 1.0 / LOG_FREQUENCY_HZ - elapsed_time
            if sleep_time > 0:
                time.sleep(sleep_time)

    def get_robot_state(self) -> Optional[RobotState]:
        """RTDE를 통해 실시간 로봇 상태를 수신하고 Pydantic 모델로 변환합니다."""
        if not self.is_connected:
            return None

        try:
            # RTDE 수신 데이터 (actual_q, actual_qd, actual_TCP_pose, safety_status)
            state_data = self.rtde_r.getActualData()
            if state_data:
                self.current_state = RobotState(
                    timestamp=time.time(),
                    joint_positions=list(state_data.actual_q),
                    joint_velocities=list(state_data.actual_qd),
                    tcp_pose=list(state_data.actual_TCP_pose),
                    safety_status=self._get_safety_status_string(state_data.safety_status),
                    is_moving=state_data.robot_mode == 7 # 7: Running mode
                )
                return self.current_state
        except Exception as e:
            print(f"Error receiving RTDE data: {e}")
            self.is_connected = False # 연결 끊김 처리
            return None
        return self.current_state

    def send_command(self, command: RobotCommand):
        """Pydantic RobotCommand 모델을 기반으로 로봇 명령을 실행합니다."""
        if not self.is_connected:
            print("Cannot send command: Not connected to URSim.")
            return

        print(f"Executing command: {command.command_type} with speed {command.speed}")

        if command.command_type == "moveJ":
            if command.target_joint_positions:
                self.rtde_c.moveJ(command.target_joint_positions, command.speed, command.acceleration)
            else:
                print("Error: moveJ command requires target_joint_positions.")

        elif command.command_type == "moveL":
            if command.target_tcp_pose:
                self.rtde_c.moveL(command.target_tcp_pose, command.speed, command.acceleration)
            else:
                print("Error: moveL command requires target_tcp_pose.")

        elif command.command_type == "speedJ":
            if command.target_joint_positions:
                # speedJ는 관절 속도를 제어합니다. target_joint_positions를 속도 벡터로 사용합니다.
                self.rtde_c.speedJ(command.target_joint_positions, command.acceleration)
            else:
                print("Error: speedJ command requires target joint velocities.")

        else:
            print(f"Unknown command type: {command.command_type}")

    def _get_safety_status_string(self, status_code: int) -> str:
        """안전 상태 코드를 문자열로 변환합니다."""
        # UR RTDE safety status codes (simplified)
        if status_code == 1: return "normal"
        if status_code == 2: return "reduced"
        if status_code == 3: return "safeguard_stop"
        if status_code == 4: return "emergency_stop"
        return "unknown"

# --- Mock RTDE Client for testing without URSim ---
class MockUR5eRTDEClient(UR5eRTDEClient):
    """URSim 연결 없이 테스트하기 위한 모의 RTDE 클라이언트."""
    def __init__(self, robot_ip: str = ROBOT_IP):
        super().__init__(robot_ip)
        self.is_connected = False
        self.mock_joint_positions = [0.0, -1.57, 1.57, -1.57, -1.57, 0.0]
        self.mock_tcp_pose = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        self.mock_safety_status = "normal"
        self.mock_is_moving = False
        self.last_command_time = time.time()

    def connect(self) -> bool:
        print("Mock connection successful.")
        self.is_connected = True
        return True

    def disconnect(self):
        self.is_connected = False
        print("Mock disconnected.")

    def get_robot_state(self) -> Optional[RobotState]:
        if not self.is_connected:
            return None

        # Simulate movement based on last command time
        if self.mock_is_moving:
            elapsed = time.time() - self.last_command_time
            # Simple simulation: move towards target over 2 seconds
            if elapsed < 2.0:
                # Simulate joint movement (e.g., linear interpolation)
                pass
            else:
                self.mock_is_moving = False

        self.current_state = RobotState(
            timestamp=time.time(),
            joint_positions=self.mock_joint_positions,
            joint_velocities=[0.0] * 6,
            tcp_pose=self.mock_tcp_pose,
            safety_status=self.mock_safety_status,
            is_moving=self.mock_is_moving
        )
        return self.current_state

    def send_command(self, command: RobotCommand):
        print(f"Mock command received: {command.command_type}")
        if command.command_type == "moveJ":
            if command.target_joint_positions:
                self.mock_joint_positions = command.target_joint_positions
                self.mock_is_moving = True
                self.last_command_time = time.time()
                print(f"Mock moveJ to {command.target_joint_positions}")
        elif command.command_type == "speedJ":
            print(f"Mock speedJ command received: {command.target_joint_positions}")
        elif command.command_type == "moveL":
            print(f"Mock moveL command received: {command.target_tcp_pose}")