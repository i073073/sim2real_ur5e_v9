# src/data_models/robot_command.py
from pydantic import BaseModel, Field
from typing import List, Optional

class RobotCommand(BaseModel):
    """Cognition Layer에서 Action Layer로 전달되는 고수준 명령 모델."""
    command_id: str = Field(description="명령 고유 ID")
    command_type: str = Field(description="명령 유형 (예: 'move_to_pose', 'pick_object', 'place_object')")
    target_pose: Optional[List[float]] = Field(default=None, description="목표 TCP 자세 [x, y, z, rx, ry, rz]")
    target_joint_positions: Optional[List[float]] = Field(default=None, description="목표 관절 위치 (6축)")
    speed: float = Field(default=0.5, description="명령 실행 속도 (0.0 ~ 1.0)")
    gripper_action: Optional[str] = Field(default=None, description="그리퍼 제어 명령 (예: 'open', 'close')")