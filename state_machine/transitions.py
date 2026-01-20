"""State transition conditions"""
from dataclasses import dataclass
from typing import TYPE_CHECKING
from .modes import VisionMode

if TYPE_CHECKING:
    from ..core.parameters import SystemParameters
    from .history import StateHistory


@dataclass
class TransitionCondition:
    """Represents a condition that triggers a state transition"""
    name: str
    target_state: VisionMode
    
    def check(self, params: 'SystemParameters', state_history: 'StateHistory') -> bool:
        """Check if this transition condition is met"""
        pass


class TransitionConditions:
    """Collection of all transition condition checkers"""
    
    @staticmethod
    def bright_lowIR(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Lux ≥ 120 lx AND IR_vis_ratio ≤ 0.3"""
        pass
    
    @staticmethod
    def dark_highIR(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Lux ≤ 50 lx AND IR_vis_ratio ≥ 0.6"""
        pass
    
    @staticmethod
    def mixedUV(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """50 < Lux < 120 OR 0.3 < IR_vis_ratio < 0.6 OR UV ≥ 0.5 mW/cm²"""
        pass
    
    @staticmethod
    def mixedLight(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """50 < Lux < 120 OR 0.3 < IR_vis_ratio < 0.6 OR UV ≥ 0.5 mW/cm²"""
        pass
    
    @staticmethod
    def stableBright(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Lux ≥ 150 lx AND IR_vis_ratio ≤ 0.25 AND UV < 0.3"""
        pass
    
    @staticmethod
    def uvHigh(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """UV ≥ 1.0 mW/cm² for ≥ 1 s"""
        pass
    
    @staticmethod
    def uvLow(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """UV ≤ 0.6 mW/cm² for ≥ 3 s"""
        pass
    
    @staticmethod
    def battLow(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Battery ≤ 15% OR predicted runtime ≤ 20 min"""
        pass
    
    @staticmethod
    def battRecovered(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Battery ≥ 25% for ≥ 10 s"""
        pass
    
    @staticmethod
    def bright_and_battRecovered(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Battery ≥ 25% for ≥ 10 s AND bright lighting"""
        pass
    
    @staticmethod
    def dark_and_battRecovered(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """Battery ≥ 25% for ≥ 10 s AND low lighting"""
        pass
    
    @staticmethod
    def trainingNeeded(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """UserLevel = New OR MotionStable = false for ≥ 10 s"""
        pass
    
    @staticmethod
    def trainingDone_bright(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """MotionStable = true for ≥ 30 s AND bright lighting"""
        pass
    
    @staticmethod
    def trainingDone_dark(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """MotionStable = true for ≥ 30 s AND low lighting"""
        pass
    
    @staticmethod
    def error(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """
        TempC ≥ 50°C for ≥ 5 s, OR
        Temperature rise > 3°C within 10 s, OR
        SensorOK = false
        This transition overrides all other transitions.
        """
        pass
    
    @staticmethod
    def safeExit(params: 'SystemParameters', history: 'StateHistory') -> bool:
        """
        TempC ≤ 42°C for ≥ 10 s, AND
        SensorOK = true
        """
        pass
