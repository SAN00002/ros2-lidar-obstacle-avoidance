# ROS2 LIDAR Obstacle Avoidance Robot

## Project Overview

This project implements an autonomous obstacle avoidance robot using **ROS2**, **LIDAR**, and **Gazebo simulation**.

The robot reads LIDAR data from the `/scan` topic and publishes velocity commands to `/cmd_vel` to navigate safely.

## Technologies Used

* ROS2 (Humble)
* Gazebo Simulator
* Python (rclpy)
* LIDAR Sensor
* TurtleBot3 Waffle Robot

## Algorithm

1. Subscribe to LIDAR scan topic `/scan`
2. Detect minimum distance in the front region
3. If obstacle detected → rotate robot
4. If path clear → move forward

## Running the Project

Launch simulation:

```
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

Run obstacle avoidance node:

```
ros2 run obstacle_avoidance obstacle_avoidance
```

## Result

The robot autonomously navigates and avoids obstacles using LIDAR sensing.
