"""Vision mode enumeration"""
from enum import Enum


class VisionMode(Enum):
    """States (Modes) for the vision system"""
    VISIBLE_LIGHT = "Visible Light"  # Normal RGB mode; used in bright visible lighting
    NIGHT_VISION = "Night Vision"  # IR-based mode for low-light environments
    ALL_VISION = "All Vision"  # Combined RGB + IR + UV mode for mixed/uncertain lighting
    UV_SENSING = "UV Sensing"  # Activated when UV exposure is elevated
    LOW_POWER = "Low Power"  # Power-saving mode with reduced resolution/refresh
    TRAINING = "Training"  # Onboarding or stability-correction mode for new users or unstable motion
    SAFE_MODE = "Safe Mode"  # Activated during thermal or sensor faults
