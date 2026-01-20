"""Infrared signal processor"""
import numpy as np
from .base import Processor
from ..core.signal import Signal


class IRProcessor(Processor):
    """Processor for infrared signal data"""
    
    def __init__(self, gain: float = 1.0, threshold: float = 0.0):
        """
        Initialize IR processor
        
        Args:
            gain: Amplification factor for IR signal (default: 1.0)
            threshold: Minimum threshold for IR signal processing (default: 0.0)
        """
        self.gain = gain
        self.threshold = threshold
    
    def process(self, signal: Signal) -> Signal:
        """
        Process infrared signal data
        
        Args:
            signal: Input signal containing IR data
            
        Returns:
            Processed signal with enhanced IR data
        """
        # Apply gain and threshold to IR signal
        processed_data = signal.signal_data.copy()
        
        # Apply threshold filtering
        processed_data = np.where(processed_data >= self.threshold, processed_data, 0)
        
        # Apply gain
        processed_data = processed_data * self.gain
        
        # Clip values to prevent overflow
        processed_data = np.clip(processed_data, 0, np.max(processed_data))
        
        return Signal(processed_data, signal.sample_rate)
