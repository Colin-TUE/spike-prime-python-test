from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Direction, Port
from pybricks.tools import wait

# Initialize the hub
hub = PrimeHub()

# Initialize the drive motors
left_motor = Motor(Port.D)
right_motor = Motor(
    Port.C, Direction.COUNTERCLOCKWISE
)  # Reverse the right motor direction


# Function to drive straight for a given distance (in cm)
def drive_straight(distance, speed=300):
    # Using approximate conversion from cm to degrees
    # This may need adjustment based on your wheel size
    degrees = distance * 17  # Adjust this multiplier based on your wheel size

    # Reset the angle of both motors
    left_motor.reset_angle(0)
    right_motor.reset_angle(0)

    # Start both motors without waiting for completion
    left_motor.run_target(speed, degrees, wait=False)
    right_motor.run_target(speed, degrees, wait=False)

    # Wait for both motors to complete their movement
    while not (left_motor.done() and right_motor.done()):
        wait(10)
    wait(100)


# Function to turn 90 degrees
def turn_90(speed=200):
    # This may need adjustment based on your robot's design

    # Reset the angle of both motors
    left_motor.reset_angle(0)
    right_motor.reset_angle(0)

    # Start both motors without waiting for completion
    left_motor.run_target(speed, 185, wait=False)
    right_motor.run_target(speed, -185, wait=False)

    # Wait for both motors to complete their movement
    while not (left_motor.done() and right_motor.done()):
        wait(10)
    wait(100)


# Drive in a square pattern
def drive_square(side_length=20):
    for _ in range(4):
        drive_straight(side_length)  # Drive forward
        turn_90()  # Turn 90 degrees


# Run the square pattern
drive_square()
