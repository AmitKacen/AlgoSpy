# AlgoSpy 🔍

A Python library for tracing and visualizing algorithm execution. AlgoSpy helps you understand how algorithms work by recording state changes during execution.

## Features

- **`@spy` Decorator**: Automatically trace function calls and state changes
- **Tracer**: Record and watch variable mutations
- **JSON Snapshots**: Export execution history for visualization

## Installation

```bash
# From the project root
pip install -e .
```

## Quick Start

```python
from algospy import spy, tracer

@spy
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        tracer.watch(left=left, right=right, mid=mid)
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

# Run the algorithm
result = binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9], 7)

# Get the execution trace
trace = tracer.get_trace()
print(trace)
```

## Usage

### The `@spy` Decorator

Wrap any function to automatically record its execution:

```python
from algospy import spy

@spy
def my_algorithm(data):
    # Your algorithm here
    pass
```

### The Tracer

Use the tracer to record specific state snapshots:

```python
from algospy import tracer

# Watch variables at a point in time
tracer.watch(variable_name=value, another_var=another_value)

# Get the full trace
trace = tracer.get_trace()

# Clear the trace
tracer.clear()
```

### Exporting to JSON

```python
from algospy import tracer

# Export trace to JSON file
tracer.export_json("trace_output.json")
```

## Examples

Check the `examples/` folder for complete examples:

- `avl_tree.py` - AVL Tree insertion with rotation tracing

## License

MIT License
