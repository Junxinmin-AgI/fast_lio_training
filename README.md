# Fast-LIO Bring-up Package

This project provides a ready-to-run ROS 2 setup to launch Fast-LIO SLAM and automatically start rosbag playback after a configurable delay. It is designed to satisfy the training "问题一" requirement: encapsulate the environment inside a Docker container, launch both the SLAM node and rosbag playback from a single launch file, and start playback 3 seconds after launch.

## Repository Layout

```
fast_lio_task/
├── Dockerfile
├── docker-compose.yaml
├── README.md
└── ros2_ws/
    ├── src/
    │   └── fast_lio_bringup/
    │       ├── fast_lio_bringup/
    │       │   ├── __init__.py
    │       │   ├── bag_trigger_node.py
    │       │   └── fast_lio_launch_utils.py
    │       ├── launch/
    │       │   └── fast_lio_bringup.launch.py
    │       ├── package.xml
    │       ├── resource/
    │       │   └── fast_lio_bringup
    │       └── setup.py
    └── install/, build/, log/ (generated after build)
```

Place Fast-LIO source code (if not installed as binary) inside `ros2_ws/src` or install it via package manager before running. The sample launch assumes the executable name `fast_lio_node` in package `fast_lio`.

## Build the Docker Image

```bash
docker compose build
```

This installs ROS 2 Humble, common Fast-LIO dependencies, and builds the bring-up package.

## Prepare Data

- Put your Fast-LIO rosbag dataset into `bags/` directory at repository root.
- By default, the launch expects `/data/fast_lio_bag`, so create a directory named `fast_lio_bag` under `bags/` containing the rosbag2 database (e.g., `metadata.yaml` and `.db3` files).

## Run the Container

```bash
docker compose up -d
docker exec -it fast_lio_training bash
```

Inside the container, source the workspace:

```bash
source /ros2_ws/install/setup.bash
```

## Launch Fast-LIO with Delayed Playback

```bash
ros2 launch fast_lio_bringup fast_lio_bringup.launch.py \
  bag_path:=/data/fast_lio_bag \
  delay_seconds:=3.0 \
  playback_rate:=1.0 \
  loop:=false
```

The launch file starts the Fast-LIO node immediately and triggers rosbag playback after 3 seconds via `bag_trigger_node`.

## Recording Demonstrations

Use a screen recorder or `ros2 bag info` output to demonstrate functionality. Ensure the video shows:

- Launch command execution.
- 3-second delay before rosbag playback begins.
- Fast-LIO topics publishing (e.g., check via `ros2 topic echo` or RViz).

Submit this project folder along with your demonstration video per training requirements.

