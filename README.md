# Webots Dead Reckoning Navigation

A Webots robotics case study where an e-puck robot uses wheel odometry, heading correction, and a state machine to navigate through target points and return to the origin through a semicircular path.

## Portfolio case study

Portfolio page will be added here after the project is connected to the main portfolio:

- Portfolio page: `https://www.jibranhussain.com/projects/dead-reckoning-navigation/`
- Finnish README: [`README.fi.md`](README.fi.md)

## Project summary

The task was to move the robot from the starting pose `(0, 0, 0)` through three target squares and then return from the red square to the origin using a semicircular route.

Route sequence:

1. Origin → green square
2. Green square → blue square
3. Blue square → red square
4. Red square → origin using a semicircular path

The solution is based on a maximum-accuracy approach. The robot estimates its pose from wheel encoder readings and uses heading correction, tolerances, and a state machine to reduce navigation error.

## Target points

| Target | Coordinate |
|---|---:|
| Green square | `(-0.15, 0.20)` |
| Blue square | `(0.30, 0.35)` |
| Red square | `(0.20, -0.10)` |
| Origin | `(0.00, 0.00)` |

## Measured endpoints

| Segment | Measured endpoint |
|---|---:|
| Origin → Green | `(-0.1440, 0.1921)` |
| Green → Blue | `(0.2909, 0.3468)` |
| Blue → Red | `(0.2020, -0.0903)` |
| Red → Origin | `(-0.0075, -0.0181)` |

Final origin error:

```text
sqrt((-0.0075)^2 + (-0.0181)^2) ≈ 0.0196 m
```

## System

- Simulation environment: Webots
- Robot model: e-puck
- Controller language: Python
- Sensors: left and right wheel encoders
- Actuators: left and right wheel motors
- Control method: dead reckoning, heading correction, state machine, and semicircular arc control

## Engineering problem

Dead reckoning navigation is sensitive to wheel radius error, wheel slip, model uncertainty, and accumulated heading error. The robot must estimate its position from wheel movement alone and still reach target points accurately enough.

## Control idea

The controller updates the robot pose from wheel encoder changes:

```text
Δs_left  = Δφ_left  * wheel_radius
Δs_right = Δφ_right * wheel_radius
Δs       = (Δs_left + Δs_right) / 2
Δθ       = (Δs_right - Δs_left) / wheel_base
```

For straight segments, the robot rotates toward the target and then drives forward while correcting heading error:

```text
error = wrap(target_angle - robot_heading)
left_speed  = drive_speed - correction
right_speed = drive_speed + correction
```

For the return path, the diameter is defined by the red square and the origin. The robot aligns to the tangent direction and then drives a semicircular arc using different left and right wheel speeds.

## State machine

The controller is organized as a state machine:

```text
ROTATE1 → LINEAR1 → ROTATE2 → LINEAR2 → ROTATE3 → LINEAR3 → ROTATE_TANGENT → CIRCULAR → STOP
```

This keeps the navigation logic readable and makes each movement phase easier to debug.

## Evidence files

| Evidence | File |
|---|---|
| Python controller | [`dead_reckoning.py`](dead_reckoning.py) |
| Technical report | [`Tehtävä3.Jibran.pdf`](Teht%C3%A4v%C3%A43.Jibran.pdf) |
| Simulation video | [`dead_reckoning.vid.Jibran.mp4`](dead_reckoning.vid.Jibran.mp4) |

## File naming note

The simulation video is currently stored as `dead_reckoning.vid.Jibran.mp4`. For a cleaner repository name, it can be manually renamed in GitHub to `dead_reckoning_simulation.mp4`.

## What this project demonstrates

- Wheel-encoder odometry
- Dead reckoning navigation
- Pose estimation
- Heading correction
- State-machine control
- Semicircular arc planning
- Simulation-based testing
- Engineering documentation

## License note

The source code is licensed under the MIT License. Report and media files are included as portfolio evidence and educational demonstration material.
