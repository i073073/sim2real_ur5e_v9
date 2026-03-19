# src/data_models.py
from pydantic import BaseModel, Field
from typing import List, Optional

class RobotState(BaseModel):
    """UR5e 로봇의 현재 상태를 나타내는 Pydantic 모델."""
    timestamp: float = Field(description="데이터 수집 시간 (UNIX timestamp)")
    joint_positions: List[float] = Field(description="현재 관절 위치 (6축)")
    joint_velocities: List[float] = Field(description="현재 관절 속도 (6축)")
    tcp_pose: List[float] = Field(description="TCP 자세 [x, y, z, rx, ry, rz]")
    safety_status: str = Field(description="로봇 안전 상태 (예: 'normal', 'reduced', 'safeguard_stop')")
    is_moving: bool = Field(description="로봇이 현재 움직이는 중인지 여부")

class RobotCommand(BaseModel):
    """Cognition Layer에서 Action Layer로 전달되는 고수준 명령 모델."""
    command_id: str = Field(description="명령 고유 ID")
    command_type: str = Field(description="명령 유형 (예: 'moveJ', 'moveL', 'speedJ')")
    target_joint_positions: Optional[List[float]] = Field(default=None, description="목표 관절 위치 (6축)")
    target_tcp_pose: Optional[List[float]] = Field(default=None, description="목표 TCP 자세 [x, y, z, rx, ry, rz]")
    speed: float = Field(default=0.5, description="명령 실행 속도 (0.0 ~ 1.0)")
    acceleration: float = Field(default=0.5, description="명령 실행 가속도 (0.0 ~ 1.0)")