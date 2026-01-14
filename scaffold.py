from typing import List, Optional
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from datetime import datetime, timedelta

class PreProcessedSignal:
    def __init__(self, signal_data: List[float], sample_rate: int):
        self.signal_data = signal_data
        self.sample_rate = sample_rate

    
class Processor(ABC):
    @abstractmethod
    def process(self, signal: PreProcessedSignal) -> PreProcessedSignal:
        pass

@dataclass
class SystemParameters:
    lux: float
    IR_vis_ratio: float
    UV: float
    temp_c: float = 0.0
    battery_percent: float = 100.0
    predicted_runtime_min: float = 0.0
    user_level: str = "Experienced"  # "New" or "Experienced"
    motion_stable: bool = True
    sensor_ok: bool = True

class VisionMode(Enum):
    """States (Modes) for the vision system"""
    VISIBLE_LIGHT = "Visible Light"  # Normal RGB mode; used in bright visible lighting
    NIGHT_VISION = "Night Vision"  # IR-based mode for low-light environments
    ALL_VISION = "All Vision"  # Combined RGB + IR + UV mode for mixed/uncertain lighting
    UV_SENSING = "UV Sensing"  # Activated when UV exposure is elevated
    LOW_POWER = "Low Power"  # Power-saving mode with reduced resolution/refresh
    TRAINING = "Training"  # Onboarding or stability-correction mode for new users or unstable motion
    SAFE_MODE = "Safe Mode"  # Activated during thermal or sensor faults

@dataclass
class TransitionCondition:
    """Represents a condition that triggers a state transition"""
    name: str
    target_state: VisionMode
    
    def check(self, params: SystemParameters, state_history: 'StateHistory') -> bool:
        """Check if this transition condition is met"""
        pass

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

class TransitionConditions:
    """Collection of all transition condition checkers"""
    
    @staticmethod
    def bright_lowIR(params: SystemParameters, history: StateHistory) -> bool:
        """Lux ≥ 120 lx AND IR_vis_ratio ≤ 0.3"""
        pass
    
    @staticmethod
    def dark_highIR(params: SystemParameters, history: StateHistory) -> bool:
        """Lux ≤ 50 lx AND IR_vis_ratio ≥ 0.6"""
        pass
    
    @staticmethod
    def mixedUV(params: SystemParameters, history: StateHistory) -> bool:
        """50 < Lux < 120 OR 0.3 < IR_vis_ratio < 0.6 OR UV ≥ 0.5 mW/cm²"""
        pass
    
    @staticmethod
    def mixedLight(params: SystemParameters, history: StateHistory) -> bool:
        """50 < Lux < 120 OR 0.3 < IR_vis_ratio < 0.6 OR UV ≥ 0.5 mW/cm²"""
        pass
    
    @staticmethod
    def stableBright(params: SystemParameters, history: StateHistory) -> bool:
        """Lux ≥ 150 lx AND IR_vis_ratio ≤ 0.25 AND UV < 0.3"""
        pass
    
    @staticmethod
    def uvHigh(params: SystemParameters, history: StateHistory) -> bool:
        """UV ≥ 1.0 mW/cm² for ≥ 1 s"""
        pass
    
    @staticmethod
    def uvLow(params: SystemParameters, history: StateHistory) -> bool:
        """UV ≤ 0.6 mW/cm² for ≥ 3 s"""
        pass
    
    @staticmethod
    def battLow(params: SystemParameters, history: StateHistory) -> bool:
        """Battery ≤ 15% OR predicted runtime ≤ 20 min"""
        pass
    
    @staticmethod
    def battRecovered(params: SystemParameters, history: StateHistory) -> bool:
        """Battery ≥ 25% for ≥ 10 s"""
        pass
    
    @staticmethod
    def bright_and_battRecovered(params: SystemParameters, history: StateHistory) -> bool:
        """Battery ≥ 25% for ≥ 10 s AND bright lighting"""
        pass
    
    @staticmethod
    def dark_and_battRecovered(params: SystemParameters, history: StateHistory) -> bool:
        """Battery ≥ 25% for ≥ 10 s AND low lighting"""
        pass
    
    @staticmethod
    def trainingNeeded(params: SystemParameters, history: StateHistory) -> bool:
        """UserLevel = New OR MotionStable = false for ≥ 10 s"""
        pass
    
    @staticmethod
    def trainingDone_bright(params: SystemParameters, history: StateHistory) -> bool:
        """MotionStable = true for ≥ 30 s AND bright lighting"""
        pass
    
    @staticmethod
    def trainingDone_dark(params: SystemParameters, history: StateHistory) -> bool:
        """MotionStable = true for ≥ 30 s AND low lighting"""
        pass
    
    @staticmethod
    def error(params: SystemParameters, history: StateHistory) -> bool:
        """
        TempC ≥ 50°C for ≥ 5 s, OR
        Temperature rise > 3°C within 10 s, OR
        SensorOK = false
        This transition overrides all other transitions.
        """
        pass
    
    @staticmethod
    def safeExit(params: SystemParameters, history: StateHistory) -> bool:
        """
        TempC ≤ 42°C for ≥ 10 s, AND
        SensorOK = true
        """
        pass

class VisionStateMachine:
    """Main state machine managing vision mode transitions"""
    
    def __init__(self):
        self.history = StateHistory()
        self.current_mode: VisionMode = VisionMode.VISIBLE_LIGHT
        self.transition_map: dict[VisionMode, list[TransitionCondition]] = {}
        self._initialize_transitions()
    
    def _initialize_transitions(self):
        """Set up all possible transitions from each state"""
        pass
    
    def update(self, params: SystemParameters):
        """Update state machine with new sensor parameters"""
        pass
    
    def _check_transitions(self, params: SystemParameters) -> Optional[VisionMode]:
        """Check all applicable transitions and return target state if any condition is met"""
        pass
    
    def _transition_to(self, new_mode: VisionMode):
        """Execute transition to new mode"""
        pass
    
    def _update_history(self, params: SystemParameters):
        """Update state history tracking for time-based conditions"""
        pass

