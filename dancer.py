from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Direction, Port, Color, Stop
from pybricks.tools import wait

# Initialize the hub
hub = PrimeHub()

# Initialize the motors and light
hip_motor = Motor(Port.F)  # Motor for rotating the dancer
arm_motor = Motor(Port.D)  # Motor for moving the arms
color_sensor = ColorSensor(Port.B)  # Color sensor for light effects

def dance_move_1():
    # Break dance spin move
    for _ in range(2):
        # Spin move with arms out
        hip_motor.run_angle(400, 180)  # Quick half spin
        arm_motor.run_angle(300, 90)  # Arms out
        color_sensor.lights.on([100, 0, 0])  # Light pattern
        wait(200)
        
        # Reverse spin with arms in
        hip_motor.run_angle(400, -180)  # Reverse spin
        arm_motor.run_angle(300, -90)  # Arms in
        color_sensor.lights.on([0, 0, 100])  # Alternate light
        wait(200)

def dance_move_2():
    # Break dance wave
    for _ in range(4):
        # Wave arms while rotating
        hip_motor.run_angle(200, 90)  # Quarter turn
        arm_motor.run_angle(400, 120)  # Quick arm up
        color_sensor.lights.on([100, 100, 0])  # Bright pattern
        wait(100)
        arm_motor.run_angle(400, -120)  # Quick arm down
        color_sensor.lights.on([0, 100, 100])  # Alternate pattern
        wait(100)

def dance_move_3():
    # Break dance freeze moves
    for _ in range(2):
        # Quick pose changes
        hip_motor.run_angle(300, 180)  # Half spin
        arm_motor.run_angle(400, 90)  # Arms out
        color_sensor.lights.on([100, 0, 0])  # Flash pattern
        wait(300)
        
        # Hold the pose
        hip_motor.run_angle(100, -45)  # Slight twist
        arm_motor.run_angle(200, 45)  # Angle arms
        color_sensor.lights.on([0, 100, 0])  # Change lights
        wait(500)  # Hold the freeze longer

def dance_routine():
    # Break dance routine
    # Start pose with light show
    color_sensor.lights.on([100, 100, 100])  # Full brightness to start
    arm_motor.run_angle(200, 45)  # Starting pose
    wait(500)
    
    # Main dance sequence
    for _ in range(2):  # Do the full routine twice
        # First move - Spin sequence
        dance_move_1()
        wait(300)  # Quick transition
        
        # Second move - Wave sequence
        dance_move_2()
        wait(300)  # Quick transition
        
        # Third move - Freeze poses
        dance_move_3()
        wait(300)  # Quick transition
    
    # Final power move
    hip_motor.run_angle(600, 720)  # Fast double spin
    arm_motor.run_angle(400, 180)  # Arms up for finale
    
    # Victory pose with light show
    for _ in range(3):
        color_sensor.lights.on([100, 0, 0])  # Red
        wait(150)
        color_sensor.lights.on([0, 100, 0])  # Green
        wait(150)
        color_sensor.lights.on([0, 0, 100])  # Blue
        wait(150)
    
    # Return to starting position
    hip_motor.run_angle(200, 0, then=Stop.HOLD)
    arm_motor.run_angle(200, 0, then=Stop.HOLD)
    color_sensor.lights.off()  # Turn off the light

# Run the dance routine
dance_routine()
