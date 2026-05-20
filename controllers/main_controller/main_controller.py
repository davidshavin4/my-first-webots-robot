from controller import Robot

# 1. Initialize the Webots Robot instance
robot = Robot()

# 2. Get the simulation time step (measured in milliseconds)
timestep = int(robot.getBasicTimeStep())

# 3. Initialize the e-puck's left and right wheel motors
left_motor = robot.getDevice('left wheel motor')
right_motor = robot.getDevice('right wheel motor')

# 4. Webots defaults to "Position Control". To control SPEED instead,
# we have to set the target position to infinity.
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))

# 5. Set the initial speed (radians per second). Max for e-puck is ~6.28
left_motor.setVelocity(3.0)
right_motor.setVelocity(3.0)

# 6. The Main Control Loop
# This runs continuously until the simulation stops
while robot.step(timestep) != -1:
    # Right now, the robot just drives straight.
    # In the future, you would read sensors here and change velocity dynamically!
    pass