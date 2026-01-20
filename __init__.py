"""
SensSub Signal Processing Package

A signal processing package for sensor data with vision state machine management.
"""

# Core components
from .core import Signal, SystemParameters

# Processors
from .processors import Processor, IRProcessor, BrightnessProcessor

# State machine
from .state_machine import (
    VisionMode,
    StateHistory,
    TransitionCondition,
    TransitionConditions,
    VisionStateMachine
)

__all__ = [
    # Core
    'Signal',
    'SystemParameters',
    # Processors
    'Processor',
    'IRProcessor',
    'BrightnessProcessor',
    # State machine
    'VisionMode',
    'StateHistory',
    'TransitionCondition',
    'TransitionConditions',
    'VisionStateMachine',
]

__version__ = '0.1.0'
