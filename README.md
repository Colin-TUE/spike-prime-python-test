# Spike Prime Python PyBricks Test Project

This repository contains Python code for interacting with LEGO® SPIKE™ Prime using PyBricks.

## Overview

A Python-based project for programming and controlling LEGO® SPIKE™ Prime hub and components using PyBricks. This project includes example programs for various robot behaviors including:

- Driving in patterns (`drive-test.py`)
- Break dancing robot (`dancer.py`)
- Color Sensor LED control (`blink.py`)
- Button interaction (`button-press.py`)
- Motor control (`motor.py`)

## Prerequisites

1. LEGO® SPIKE™ Prime hub and components
2. Python 3.7 or higher
3. Visual Studio Code
4. Python or Pylance extension for VS Code
5. Python Debugger extension for VS Code

## Setup Instructions

In VS Code use the Command Palette to create a virtual environment and activate it.
Or create a local ennvironment using ASDF (and run `asdf install` and then `pip install -r requirements.txt`).

## Running the Examples

1. **Connect your SPIKE™ Prime Hub**
   - Turn on your SPIKE™ Prime hub
   - Make sure that it has the PuBricks firmware installed on it.
     - If not installed, use the PyBrick coding app to install the required firmware.
   - Turn on Bluetooth (should be blinking blue).

2. **Run a Program**
   - Open any example file (e.g., `dancer.py`)
   - Update the hub name in the launch configuration if needed
   - Press F5 or use the Run menu to execute the program

### Example Programs

1. **Drive Test** (`drive-test.py`)
   - Demonstrates basic driving patterns
   - Motors should be connected to ports C and D

2. **Break Dancer** (`dancer.py`)
   - Creates a dancing robot based on the [SPIKE™ Prime Break Dance lesson](https://education.lego.com/en-us/lessons/prime-life-hacks/break-dance/)
   - Requires:
     - Hip motor on port F
     - Arm motor on port D
     - Color sensor on port B

3. **Button Test** (`button-press.py`)
   - Shows how to interact with the hub's buttons

4. **Motor Control** (`motor.py`)
   - Basic motor control examples

## Troubleshooting

- Ensure your hub is charged and turned on
- Verify Bluetooth connection is active
- Check port connections match the program
- Confirm the hub name in launch.json matches your hub's name

## References

For more information about LEGO® SPIKE™ Prime programming:

- [SPIKE™ Prime Official Documentation](https://education.lego.com/en-us/product-resources/spike-prime/)
- [SPIKE™ Prime Break Dance Lessons](https://education.lego.com/en-us/lessons/prime-life-hacks/break-dance/)
- [Python API Documentation as in the coding app](https://tuftsceeo.github.io/SPIKEPythonDocs/SPIKE3.html#lls-help-python-spm-app)
- [Python API Documentation Source](https://github.com/tuftsceeo/SPIKEPythonDocs)
- [PyBricks Documentation](https://docs.pybricks.com/en/latest)
- [Using PyBricks with VSCode](https://pybricks.com/project/pybricks-other-editors/)
- [PyBricks coding app](https://code.pybricks.com/)
