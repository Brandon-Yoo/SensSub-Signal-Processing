"""State history tracking"""
from typing import List, Optional
from datetime import datetime
from .modes import VisionMode


class StateHistory:
    """Tracks state history for time-based conditions"""
    def __init__(self):
        self.current_state: VisionMode = VisionMode.VISIBLE_LIGHT
        self.state_start_time: datetime = datetime.now()
        self.uv_high_start: Optional[datetime] = None
        self.uv_low_start: Optional[datetime] = None
        self.batt_recovered_start: Optional[datetime] = None
        self.motion_unstable_start: Optional[datetime] = None
        self.motion_stable_start: Optional[datetime] = None
        self.temp_high_start: Optional[datetime] = None
        self.temp_stable_start: Optional[datetime] = None
        self.temp_readings: List[tuple[datetime, float]] = []  # (timestamp, temp)
        self.sensor_ok_start: Optional[datetime] = None
