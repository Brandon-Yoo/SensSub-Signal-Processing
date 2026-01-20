# SensSub Signal Processing

A signal processing package for sensor data with vision state machine management.

## Project Structure

```
SensSub-Signal-Processing/
├── __init__.py              # Main package exports
├── README.md                # This file
├── scaffold.py              # Legacy file (can be removed if migrated)
│
├── core/                    # Core data structures
│   ├── __init__.py
│   ├── signal.py            # Signal class
│   └── parameters.py        # SystemParameters dataclass
│
├── processors/              # Signal processors
│   ├── __init__.py
│   ├── base.py              # Processor abstract base class
│   ├── ir_processor.py      # IRProcessor implementation
│   └── brightness_processor.py  # BrightnessProcessor implementation
│
└── state_machine/           # Vision state machine components
    ├── __init__.py
    ├── modes.py             # VisionMode enum
    ├── history.py           # StateHistory class
    ├── transitions.py       # TransitionCondition and TransitionConditions
    └── state_machine.py     # VisionStateMachine class
```

## Usage

### Importing Components

```python
# Import everything from main package
from SensSub_Signal_Processing import (
    Signal,
    SystemParameters,
    IRProcessor,
    BrightnessProcessor,
    VisionStateMachine,
    VisionMode
)

# Or import from specific modules
from SensSub_Signal_Processing.core import Signal, SystemParameters
from SensSub_Signal_Processing.processors import IRProcessor, BrightnessProcessor
from SensSub_Signal_Processing.state_machine import VisionStateMachine, VisionMode
```

### Using Processors

```python
import numpy as np
from SensSub_Signal_Processing import Signal, IRProcessor, BrightnessProcessor

# Create a signal
signal_data = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
signal = Signal(signal_data, sample_rate=1000)

# Process with IR processor
ir_processor = IRProcessor(gain=1.5, threshold=0.5)
processed_ir = ir_processor.process(signal)

# Process with Brightness processor
brightness_processor = BrightnessProcessor(gain=1.2, smoothing_window=5)
processed_brightness = brightness_processor.process(signal)
```

### Using State Machine

```python
from SensSub_Signal_Processing import SystemParameters, VisionStateMachine

# Create system parameters
params = SystemParameters(
    lux=150.0,
    IR_vis_ratio=0.2,
    UV=0.1,
    temp_c=25.0,
    battery_percent=80.0
)

# Initialize and update state machine
state_machine = VisionStateMachine()
state_machine.update(params)
current_mode = state_machine.current_mode
```

## Modules

### Core
- **Signal**: Container for signal data and sample rate
- **SystemParameters**: Dataclass containing all system sensor parameters

### Processors
- **Processor**: Abstract base class for signal processors
- **IRProcessor**: Processes infrared signals with threshold filtering and gain
- **BrightnessProcessor**: Processes brightness/lux signals with smoothing and gain

### State Machine
- **VisionMode**: Enumeration of vision system modes
- **StateHistory**: Tracks state history for time-based conditions
- **TransitionCondition**: Represents a state transition condition
- **TransitionConditions**: Collection of transition condition checkers
- **VisionStateMachine**: Main state machine managing vision mode transitions

## Dependencies

- `numpy`: For signal data processing
- Python 3.8+ (for type hints and dataclasses)
