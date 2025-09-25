from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, ForceSensor, UltrasonicSensor
from pybricks.parameters import Direction, Port, Stop
from pybricks.tools import wait

# Initialize the hub
hub = PrimeHub()

# Initialize the drive motors and sensors
left_motor = Motor(Port.D)
right_motor = Motor(
    Port.C, Direction.COUNTERCLOCKWISE
)  # Reverse the right motor direction
touch_sensor = ForceSensor(Port.A)
color_sensor = ColorSensor(Port.B)
distance_sensor = UltrasonicSensor(Port.F)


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
def turn_90(speed=200, direction="right"):
    # Reset the angle of both motors
    left_motor.reset_angle(0)
    right_motor.reset_angle(0)

    # Calculate turning angles based on direction
    if direction == "right":
        left_angle = 185
        right_angle = -185
    else:  # turn left
        left_angle = -185
        right_angle = 185

    # Start both motors without waiting for completion
    left_motor.run_target(speed, left_angle, wait=False)
    right_motor.run_target(speed, right_angle, wait=False)

    # Wait for both motors to complete their movement
    while not (left_motor.done() and right_motor.done()):
        wait(10)
    wait(100)


def stop_motors():
    left_motor.hold()
    right_motor.hold()


def check_obstacles():
    # Check distance to obstacle (in cm)
    distance = distance_sensor.distance() / 10  # Convert mm to cm
    return distance < 20  # Return True if obstacle is closer than 20cm


def avoid_obstacle():
    stop_motors()
    # Back up a little
    drive_straight(-10)
    # Turn right
    turn_90(direction="right")
    # Move forward a bit
    drive_straight(20)
    # Turn left to resume original direction
    turn_90(direction="left")


# Main driving loop
def main():
    print("Starting obstacle avoidance drive")
    while True:
        if touch_sensor.pressed():
            print("Touch sensor pressed - stopping")
            break

        if check_obstacles():
            print("Obstacle detected!")
            avoid_obstacle()
        else:
            # Drive forward continuously but in small segments
            # to frequently check for obstacles
            drive_straight(10, speed=200)

        wait(100)  # Small delay to prevent sensor flooding

    stop_motors()
    print("Drive complete")


# Run the program
main()
