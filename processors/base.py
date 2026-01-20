"""Base processor abstract class"""
from abc import ABC, abstractmethod
from ..core.signal import Signal


class Processor(ABC):
    """Abstract base class for signal processors"""
    
    @abstractmethod
    def process(self, signal: Signal) -> Signal:
        """
        Process a signal and return the processed result
        
        Args:
            signal: Input signal to process
            
        Returns:
            Processed signal
        """
        pass
