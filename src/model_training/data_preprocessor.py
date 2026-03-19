# src/model_training/data_preprocessor.py (DT adaptation)
import json
import numpy as np
from typing import List, Dict, Any, Tuple
from src.data_models import RobotState

# --- Configuration ---
VALIDATED_DATA_PATH = "data/validated_data.jsonl"
SEQUENCE_LENGTH = 10 # Transformer 입력 시퀀스 길이

def load_validated_data(file_path: str) -> List[RobotState]:
    """JSON Lines 파일에서 RobotState 데이터를 로드합니다."""
    # ... (existing load logic) ...
    data_records: List[RobotState] = []
    try:
        with open(file_path, 'r') as f:
            for line in f:
                try:
                    record_dict = json.loads(line)
                    state = RobotState(**record_dict)
                    data_records.append(state)
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON line: {e}")
                except Exception as e:
                    print(f"Error validating data record: {e}")
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
    return data_records

def create_dt_dataset(data_records: List[RobotState], sequence_length: int) -> Tuple[np.ndarray, np.ndarray]:
    """
    Decision Transformer를 위한 시퀀스 데이터셋을 생성합니다.
    Input: [Return-to-Go, state_1, action_1, state_2, action_2, ..., state_t]
    Output: action_t
    """
    inputs = []
    outputs = []

    # 1. 데이터 레코드에서 state, action, reward 추출 (action과 reward는 별도 로깅 필요)
    # Note: For a real DT implementation, we need to log actions taken by the robot.
    # Assuming we have a dataset of (state, action, reward) tuples.
    # For this mock, we'll simulate actions and rewards.
    # Let's assume 'action' is the difference between current and next joint position.
    # Let's assume 'reward' is calculated based on movement efficiency.

    # 2. Return-to-Go (RTG) 계산 (시퀀스 역순으로 보상 합산)
    # For simplicity, we'll mock RTG calculation.
    # In practice, we calculate RTG = sum(gamma^i * reward_i) from t to end.

    # 3. 시퀀스 생성 (Transformer input format)
    # Example: [RTG_t, state_t, action_t, RTG_{t+1}, state_{t+1}, action_{t+1}, ...]
    # For simplicity, let's create a mock dataset structure.
    # We need to ensure the data format matches the DT model's input requirements.

    # Mock data generation for DT input (simplified)
    num_records = len(data_records)
    for i in range(num_records - sequence_length):
        # Create input sequence (state, action, reward) for sequence_length steps
        input_sequence = []
        for j in range(sequence_length):
            state = data_records[i + j].joint_positions + data_records[i + j].joint_velocities
            # Mock action (e.g., next joint position)
            action = data_records[i + j + 1].joint_positions
            # Mock reward (e.g., negative distance to target)
            reward = -np.linalg.norm(np.array(data_records[i + j].tcp_pose[:3]) - np.array([0.5, 0.0, 0.5]))
            input_sequence.extend(state + action + [reward]) # Simplified sequence structure

        # Target action (action at t+sequence_length)
        target_action = data_records[i + sequence_length].joint_positions

        inputs.append(input_sequence)
        outputs.append(target_action)

    return np.array(inputs), np.array(outputs)