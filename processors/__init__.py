"""Signal processors"""
from .base import Processor
from .ir_processor import IRProcessor
from .brightness_processor import BrightnessProcessor

__all__ = ['Processor', 'IRProcessor', 'BrightnessProcessor']
