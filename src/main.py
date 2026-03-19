# src/main.py
import yaml
import numpy as np
from typing import List, Dict

# --- Mock Genesis Simulation Engine ---
# Genesis 시뮬레이터의 핵심 기능을 모방한 클래스입니다.
# 실제 Genesis API는 로봇 모델 로딩, FK 계산, 렌더링 기능을 제공합니다.
class GenesisSimulator:
    def __init__(self, config_path: str):
        self.config = self._load_config(config_path)
        self.robot_model = None
        self.tcp_offset = self.config['tcp']['offset']
        self.tcp_link_name = self.config['tcp']['link_name']
        self.joint_names = self.config['robot']['joint_names']
        self.joint_positions = self.config['robot']['initial_joint_positions']
        self.tcp_position_history = []

    def _load_config(self, config_path: str) -> Dict:
        """YAML 설정 파일을 로드합니다."""
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)

    def load_urdf_model(self):
        """URDF 모델을 시뮬레이터에 로드합니다. (모의 구현)"""
        print(f"Loading URDF model from: {self.config['robot']['model_path']}")
        # 실제 Genesis API 호출: self.robot_model = genesis.load_model(self.config['robot']['model_path'])
        # 여기서는 로봇 모델의 기구학적 구조를 가상으로 표현합니다.
        self.robot_model = {
            "name": "UR5e",
            "num_joints": len(self.joint_names),
            "joint_limits": [(-6.28, 6.28)] * len(self.joint_names) # Simplified limits
        }
        print(f"Robot model '{self.robot_model['name']}' loaded successfully.")

    def calculate_forward_kinematics(self, joint_values: List[float]) -> List[float]:
        """
        현재 관절값에 대한 TCP 위치를 계산합니다.
        실제 시뮬레이터는 내부적으로 FK 엔진을 사용하여 계산합니다.
        여기서는 간단한 더미 계산을 수행합니다.
        """
        # 실제 Genesis API 호출: tcp_pose = self.robot_model.get_tcp_pose(joint_values, self.tcp_link_name)
        # S2R 갭 분석을 위해 TCP 오프셋을 적용합니다.
        # (x, y, z) = f(joint_values) + tcp_offset
        
        # 더미 FK 계산 (실제 로봇의 FK는 복잡한 행렬 연산을 포함합니다.)
        # 예시: 관절값에 따라 TCP 위치가 변하는 것을 시뮬레이션합니다.
        # TCP 위치는 관절값의 합에 비례한다고 가정합니다.
        base_x = np.cos(joint_values[0]) * np.sin(joint_values[1]) * 0.5
        base_y = np.sin(joint_values[0]) * np.sin(joint_values[1]) * 0.5
        base_z = np.cos(joint_values[1]) * 0.5 + np.sum(joint_values[2:]) * 0.01
        
        # TCP 오프셋 적용 (tool0 링크 기준 50mm Z축 오프셋)
        tcp_x = base_x + self.tcp_offset[0]
        tcp_y = base_y + self.tcp_offset[1]
        tcp_z = base_z + self.tcp_offset[2]
        
        return [tcp_x, tcp_y, tcp_z]

    def update_robot_state(self, new_joint_values: List[float]):
        """로봇의 관절값을 업데이트하고 TCP 위치를 계산합니다."""
        if len(new_joint_values) != self.robot_model['num_joints']:
            print(f"Error: Expected {self.robot_model['num_joints']} joint values, got {len(new_joint_values)}.")
            return

        self.joint_positions = new_joint_values
        current_tcp_position = self.calculate_forward_kinematics(self.joint_positions)
        self.tcp_position_history.append(current_tcp_position)
        print(f"Robot state updated. Current TCP position: {current_tcp_position}")

    def render_point_trail(self):
        """
        TCP 궤적을 시각화합니다.
        실제 시뮬레이터 렌더링 엔진을 사용하여 3D 공간에 포인트를 그립니다.
        """
        print("\n--- Trajectory Visualization ---")
        print(f"Rendering point trail with {len(self.tcp_position_history)} points.")
        # 실제 렌더링 API 호출: genesis.render_points(self.tcp_position_history)
        for i, pos in enumerate(self.tcp_position_history):
            print(f"Point {i}: {pos}")
        print("------------------------------")

    def run_simulation_loop(self):
        """시뮬레이션 메인 루프 및 사용자 인터페이스."""
        print("Starting UR5e Sim2Real Simulator...")
        self.load_urdf_model()

        while True:
            print("\n--- Joint Input Interface ---")
            print(f"Current Joint Positions: {self.joint_positions}")
            print("Enter new joint positions (6 values separated by space) or 'q' to quit:")
            
            user_input = input("> ")
            if user_input.lower() == 'q':
                break

            try:
                new_joint_values = [float(val) for val in user_input.split()]
                if len(new_joint_values) == self.robot_model['num_joints']:
                    self.update_robot_state(new_joint_values)
                    self.render_point_trail()
                else:
                    print(f"Invalid input. Please enter exactly {self.robot_model['num_joints']} values.")
            except ValueError:
                print("Invalid input format. Please enter numbers only.")

        print("Simulation finished.")

# --- Main execution ---
if __name__ == "__main__":
    # 1. 시뮬레이터 초기화 및 설정 로드
    sim = GenesisSimulator("config/sim_settings.yaml")

    # 2. 초기 궤적 시각화를 위한 초기 상태 업데이트
    sim.update_robot_state(sim.joint_positions)

    # 3. 시뮬레이션 루프 실행 (관절값 입력 및 궤적 렌더링)
    sim.run_simulation_loop()