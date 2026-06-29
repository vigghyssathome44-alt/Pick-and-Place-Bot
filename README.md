# Perception-Driven Pick-and-Place Robot

## What it does

A simulated robotic arm that autonomously detects a target object
using an overhead camera and moves to its location — no manual
input required.

## Pipeline

Camera (Gazebo) → HSV Detection → Pixel-to-World Transform
→ ROS2 Topic → MoveIt2 Motion Planner → Panda Arm (RViz)

## Stack

* ROS2 Humble
* MoveIt2
* Gazebo
* OpenCV + cv_bridge
* Python

## How to Run

### Terminal 1 : Gazebo world

```bash
ros2 launch pick_place_bot pick_place.launch.py
```

### Terminal 2 : MoveIt2

```bash
ros2 launch moveit_resources_panda_moveit_config demo.launch.py
```

### Terminal 3 : Object detector

```bash
ros2 run pick_place_bot object_detector
```

### Terminal 4 : Motion planner

```bash
ros2 run pick_place_bot motion_planner
```

## What I'd add next

* Gripper actuation with force feedback
* Depth camera for 3D pose estimation
* Multi-object sorting by color
