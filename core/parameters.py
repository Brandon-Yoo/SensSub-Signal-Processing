"""System parameters data structures"""
from dataclasses import dataclass


@dataclass
class SystemParameters:
    """System parameters for vision state machine"""
    lux: float
    IR_vis_ratio: float
    UV: float
    temp_c: float = 0.0
    battery_percent: float = 100.0
    predicted_runtime_min: float = 0.0
    user_level: str = "Experienced"  # "New" or "Experienced"
    motion_stable: bool = True
    sensor_ok: bool = True
