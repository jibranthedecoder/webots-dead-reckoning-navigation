from controller import Robot
from math import cos, sin, pi, atan2, sqrt

def wrap_to_pi(angle):
    return (angle + pi) % (2 * pi) - pi

def vec_len(x):
    return (x[0]**2 + x[1]**2)**0.5

# create the Robot instance.
robot = Robot()

# get the time step of the current world.
timestep = int(robot.getBasicTimeStep())

MAX_SPEED = 6.28  # rad/s

WHEEL_RADIUS = 0.019985  # m
MSEC = 1e-3
WHEEL_BASE = 0.057  # m

# Actuators
left_motor = robot.getDevice('left wheel motor')
right_motor = robot.getDevice('right wheel motor')
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))

# Sensors
left_wheel_sensor = robot.getDevice('left wheel sensor')
right_wheel_sensor = robot.getDevice('right wheel sensor')
left_wheel_sensor.enable(timestep)
right_wheel_sensor.enable(timestep)

# Robot initial pose (odometry state)
rob_x_coord = 0.0
rob_y_coord = 0.0
rob_theta = 0.0

prev_left_phi = 0.0
prev_right_phi = 0.0

# Object locations (squares to visit)
green_pos_x = -0.15
green_pos_y = 0.20

blue_pos_x = 0.30
blue_pos_y = 0.35

red_pos_x = 0.20
red_pos_y = -0.10

current = 'ROTATE1'
print_info = True

# tuning
ANGLE_TOL = 0.02   # rad
DIST_TOL  = 0.01   # m

TURN_W = 0.35 * MAX_SPEED
DRIVE_W = 0.25 * MAX_SPEED

# For semicircle (red -> origin)
circle_cx = 0.0
circle_cy = 0.0
circle_R = 0.0
start_ang = 0.0
dir_sign = 1          # +1 CCW, -1 CW
tangent_goal = 0.0

# Main loop
while robot.step(timestep) != -1:

    # ODOMETRY
    left_phi = left_wheel_sensor.getValue()
    right_phi = right_wheel_sensor.getValue()

    delta_left_phi = left_phi - prev_left_phi
    delta_right_phi = right_phi - prev_right_phi
    prev_left_phi = left_phi
    prev_right_phi = right_phi

    delta_left_dist = delta_left_phi * WHEEL_RADIUS
    delta_right_dist = delta_right_phi * WHEEL_RADIUS

    delta_dist = (delta_left_dist + delta_right_dist) / 2.0
    delta_theta = (delta_right_dist - delta_left_dist) / WHEEL_BASE

    theta_mid = rob_theta + delta_theta / 2.0
    rob_x_coord += delta_dist * cos(theta_mid)
    rob_y_coord += delta_dist * sin(theta_mid)
    rob_theta = wrap_to_pi(rob_theta + delta_theta)

    if print_info:
        print("x_model:", rob_x_coord)
        print("y_model:", rob_y_coord)
        print("th_model:", rob_theta)
        print("current_state:", current)

    # defaults each loop
    u_left = 0.0
    u_right = 0.0

    # STATE MACHINE
    if current == 'ROTATE1':
        target = atan2(green_pos_y - rob_y_coord, green_pos_x - rob_x_coord)
        err = wrap_to_pi(target - rob_theta)

        if err > 0:
            u_left = -TURN_W
            u_right = TURN_W
        else:
            u_left = TURN_W
            u_right = -TURN_W

        if (err * err) < (ANGLE_TOL * ANGLE_TOL):
            current = 'LINEAR1'

    elif current == 'LINEAR1':
        target = atan2(green_pos_y - rob_y_coord, green_pos_x - rob_x_coord)
        err = wrap_to_pi(target - rob_theta)

        # small heading correction while driving
        corr = 1.5 * err
        u_left = DRIVE_W - corr
        u_right = DRIVE_W + corr

        # clamp
        if u_left > MAX_SPEED: u_left = MAX_SPEED
        if u_left < -MAX_SPEED: u_left = -MAX_SPEED
        if u_right > MAX_SPEED: u_right = MAX_SPEED
        if u_right < -MAX_SPEED: u_right = -MAX_SPEED

        if vec_len([rob_x_coord - green_pos_x, rob_y_coord - green_pos_y]) < DIST_TOL:
            current = 'ROTATE2'
            print("END GREEN:", rob_x_coord, rob_y_coord)

    elif current == 'ROTATE2':
        target = atan2(blue_pos_y - rob_y_coord, blue_pos_x - rob_x_coord)
        err = wrap_to_pi(target - rob_theta)

        if err > 0:
            u_left = -TURN_W
            u_right = TURN_W
        else:
            u_left = TURN_W
            u_right = -TURN_W

        if (err * err) < (ANGLE_TOL * ANGLE_TOL):
            current = 'LINEAR2'

    elif current == 'LINEAR2':
        target = atan2(blue_pos_y - rob_y_coord, blue_pos_x - rob_x_coord)
        err = wrap_to_pi(target - rob_theta)

        corr = 1.5 * err
        u_left = DRIVE_W - corr
        u_right = DRIVE_W + corr

        if u_left > MAX_SPEED: u_left = MAX_SPEED
        if u_left < -MAX_SPEED: u_left = -MAX_SPEED
        if u_right > MAX_SPEED: u_right = MAX_SPEED
        if u_right < -MAX_SPEED: u_right = -MAX_SPEED

        if vec_len([rob_x_coord - blue_pos_x, rob_y_coord - blue_pos_y]) < DIST_TOL:
            current = 'ROTATE3'
            print("END BLUE:", rob_x_coord, rob_y_coord)

    elif current == 'ROTATE3':
        target = atan2(red_pos_y - rob_y_coord, red_pos_x - rob_x_coord)
        err = wrap_to_pi(target - rob_theta)

        if err > 0:
            u_left = -TURN_W
            u_right = TURN_W
        else:
            u_left = TURN_W
            u_right = -TURN_W

        if (err * err) < (ANGLE_TOL * ANGLE_TOL):
            current = 'LINEAR3'

    elif current == 'LINEAR3':
        target = atan2(red_pos_y - rob_y_coord, red_pos_x - rob_x_coord)
        err = wrap_to_pi(target - rob_theta)

        corr = 1.5 * err
        u_left = DRIVE_W - corr
        u_right = DRIVE_W + corr

        if u_left > MAX_SPEED: u_left = MAX_SPEED
        if u_left < -MAX_SPEED: u_left = -MAX_SPEED
        if u_right > MAX_SPEED: u_right = MAX_SPEED
        if u_right < -MAX_SPEED: u_right = -MAX_SPEED

        if vec_len([rob_x_coord - red_pos_x, rob_y_coord - red_pos_y]) < DIST_TOL:
            print("END RED:", rob_x_coord, rob_y_coord)
            # setup semicircle: diameter endpoints = (red) and (origin)
            circle_cx = (red_pos_x + 0.0) / 2.0
            circle_cy = (red_pos_y + 0.0) / 2.0
            circle_R = vec_len([red_pos_x - 0.0, red_pos_y - 0.0]) / 2.0

            start_ang = atan2(red_pos_y - circle_cy, red_pos_x - circle_cx)

            # choose CW/CCW based on smallest rotation to tangent direction
            tangent_ccw = wrap_to_pi(start_ang + pi/2)
            tangent_cw  = wrap_to_pi(start_ang - pi/2)

            err_ccw = wrap_to_pi(tangent_ccw - rob_theta)
            err_cw  = wrap_to_pi(tangent_cw - rob_theta)

            if (err_ccw * err_ccw) <= (err_cw * err_cw):
                dir_sign = 1
                tangent_goal = tangent_ccw
            else:
                dir_sign = -1
                tangent_goal = tangent_cw

            current = 'ROTATE_TANGENT'

    elif current == 'ROTATE_TANGENT':
        err = wrap_to_pi(tangent_goal - rob_theta)

        if err > 0:
            u_left = -TURN_W
            u_right = TURN_W
        else:
            u_left = TURN_W
            u_right = -TURN_W

        if (err * err) < (ANGLE_TOL * ANGLE_TOL):
            current = 'CIRCULAR'

    elif current == 'CIRCULAR':
        # stop if close enough to origin
        if vec_len([rob_x_coord, rob_y_coord]) < 0.02:
            print("END ORIGIN:", rob_x_coord, rob_y_coord)
            current = 'STOP'
        else:
            # how much we have swept around the circle center
            now_ang = atan2(rob_y_coord - circle_cy, rob_x_coord - circle_cx)
            swept = wrap_to_pi(now_ang - start_ang)

            # finish after half circle
            if dir_sign == 1 and swept >= (pi - 0.05):
                print("END ORIGIN:", rob_x_coord, rob_y_coord)
                current = 'STOP'
            elif dir_sign == -1 and swept <= (-pi + 0.05):
                print("END ORIGIN:", rob_x_coord, rob_y_coord)
                current = 'STOP'

            # drive circular arc with v and Omega = v/R
            v = 0.05  # m/s (small = more stable)
            Omega = dir_sign * (v / circle_R)

            v_r = v + Omega * (WHEEL_BASE / 2.0)
            v_l = v - Omega * (WHEEL_BASE / 2.0)

            u_right = v_r / WHEEL_RADIUS
            u_left  = v_l / WHEEL_RADIUS

            if u_left > MAX_SPEED: u_left = MAX_SPEED
            if u_left < -MAX_SPEED: u_left = -MAX_SPEED
            if u_right > MAX_SPEED: u_right = MAX_SPEED
            if u_right < -MAX_SPEED: u_right = -MAX_SPEED

    elif current == 'STOP':
        u_left = 0.0
        u_right = 0.0

    # Apply
    left_motor.setVelocity(u_left)
    right_motor.setVelocity(u_right)
