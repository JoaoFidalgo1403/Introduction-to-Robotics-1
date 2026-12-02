# Introduction to Robotics 1: Localization

First mini-project for the **Introduction to Robotics** course at Instituto Superior Técnico, 2024/2025.

Estimating where a **TurtleBot3** robot is, using **ROS**, and measuring how accurate each estimate is against **motion-capture ground truth**. We compare two classic localization methods: an **Extended Kalman Filter** and **AMCL** (a particle filter), first on recorded datasets and then on our own run in the classroom.

## Course Objectives

- Recognise the main modules of a robotic system (perception, navigation, decision-making and task execution) and how they fit together
- Learn the main techniques for modelling, sensor processing, navigation and decision-making in robotics, applying artificial intelligence to build autonomous robots

## What We Did

**Extended Kalman Filter** (`robot_localization`): fuses the robot's **wheel odometry** and **IMU** in 2D mode, with an occasional absolute position fix (taken from the motion-capture system and throttled to 1 Hz) to correct the drift that builds up from odometry alone.

**AMCL** (Adaptive Monte Carlo Localization): a **particle filter** that matches the robot's **lidar scans** against a pre-built map of the environment, keeping many guesses of the robot's pose and resampling the ones that best explain what the robot sees.

**Ground truth and error:** the motion-capture data is converted into the map's frame, so the estimated and true trajectories can be shown side by side in RViz. A dedicated node computes the **position error** between them over time and plots it.

**Classroom run:** we recorded our own dataset driving the robot around the classroom, and ran AMCL on it with a map of the room.

## Running

Requires ROS 1 with the TurtleBot3 packages, `robot_localization` and `amcl`. This repository holds the files we wrote or changed inside the course's `turtlebot3_datasets` package (its `package.xml` and `CMakeLists.txt` aren't included). The datasets are downloaded with `scripts/download_dataset.sh`.

```bash
roslaunch turtlebot3_datasets turtlebot3_EKF.launch        # EKF on the dataset
roslaunch turtlebot3_datasets turtlebot3_AMCL.launch       # AMCL on the dataset
roslaunch turtlebot3_datasets turtlebot3_classroom.launch  # AMCL on our classroom run
```

Each launch file plays the recording, starts the localization method, the ground-truth and error nodes, and RViz with the matching configuration.

## Repository Structure

```
launch/    # One launch file per experiment (EKF, AMCL, classroom)
scripts/   # Ground-truth conversion, estimated paths, error calculation, dataset download
rviz/      # RViz configurations for each experiment
data/      # Classroom map and our recorded classroom run
```

## Authors

- João Fidalgo
- Tomás Cruz
