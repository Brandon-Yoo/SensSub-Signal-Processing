"""Signal data structures"""
import numpy as np


class Signal:
    """Represents a signal with data and sample rate"""
    def __init__(self, signal_data: np.ndarray, sample_rate: int):
        self.signal_data = signal_data
        self.sample_rate = sample_rate
