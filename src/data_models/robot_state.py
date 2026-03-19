# src/data_models/robot_state.py
from pydantic import BaseModel, Field
from typing import List

class RobotState(BaseModel):
    """UR5e 로봇의 현재 상태를 나타내는 Pydantic 모델."""
    timestamp: float = Field(description="데이터 수집 시간 (UNIX timestamp)")
    joint_positions: List[float] = Field(description="현재 관절 위치 (6축)")
    joint_velocities: List[float] = Field(description="현재 관절 속도 (6축)")
    tcp_pose: List[float] = Field(description="TCP 자세 [x, y, z, rx, ry, rz]")
    safety_status: str = Field(description="로봇 안전 상태 (예: 'normal', 'reduced', 'safeguard_stop')")
    is_moving: bool = Field(description="로봇이 현재 움직이는 중인지 여부")