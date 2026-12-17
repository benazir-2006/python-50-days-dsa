# Multi-Unit Converter (`p4_multi_unit_converter.py`)

A simple, modular Python program for converting units across length, weight, and temperature using reusable functions, default parameters, and `return` values.

## Features
- **KM to Meter (`km_to_m`)**: Converts kilometers to meters (`km * 1000`)
- **KG to Gram (`kg_to_g`)**: Converts kilograms to grams (`kg * 1000`)
- **Celsius to Fahrenheit (`c_to_f`)**: Converts Celsius to Fahrenheit (`(c * 9 / 5) + 32`)
- **Central Router (`convert_unit`)**: Routes user selection to the matching conversion function and returns `None` for invalid choices

## How to Run
```bash
python p4_multi_unit_converter.py
```

## Example Output
```text
1. KM to Meter
2. KG to Gram
3. Celsius to Fahrenheit
Enter choice (1-3): 1
Enter value: 2.5
Converted value: 2500.0
```

## Concepts Practiced
- Defining functions with `def`
- Parameters vs. arguments
- Default parameter values (`= 0`)
- Passing results back with `return` and checking with `is not None`

