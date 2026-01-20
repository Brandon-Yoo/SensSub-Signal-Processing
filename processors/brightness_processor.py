"""Brightness signal processor"""
import numpy as np
from .base import Processor
from ..core.signal import Signal


class BrightnessProcessor(Processor):
    """Processor for brightness/lux signal data"""
    
    def __init__(self, gain: float = 1.0, smoothing_window: int = 5):
        """
        Initialize Brightness processor
        
        Args:
            gain: Amplification factor for brightness signal (default: 1.0)
            smoothing_window: Window size for moving average smoothing (default: 5)
        """
        self.gain = gain
        self.smoothing_window = smoothing_window
    
    def process(self, signal: Signal) -> Signal:
        """
        Process brightness signal data
        
        Args:
            signal: Input signal containing brightness/lux data
            
        Returns:
            Processed signal with smoothed and enhanced brightness data
        """
        processed_data = signal.signal_data.copy()
        
        # Apply moving average smoothing to reduce noise
        if len(processed_data) > self.smoothing_window:
            # Pad the signal for proper convolution
            pad_width = self.smoothing_window // 2
            padded = np.pad(processed_data, pad_width, mode='edge')
            
            # Apply moving average filter
            kernel = np.ones(self.smoothing_window) / self.smoothing_window
            processed_data = np.convolve(padded, kernel, mode='valid')
        
        # Apply gain
        processed_data = processed_data * self.gain
        
        # Ensure non-negative values (lux cannot be negative)
        processed_data = np.maximum(processed_data, 0)
        
        return Signal(processed_data, signal.sample_rate)
