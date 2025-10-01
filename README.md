# Fast-LIO Bring-up Package

This project provides a ready-to-run ROS 2 Jazzy setup to launch Fast-LIO SLAM and automatically start rosbag playback after a configurable delay. It is designed to satisfy the training "问题一" requirement: encapsulate the environment inside a Docker container, launch both the SLAM node and rosbag playback from a single launch file, and start playback 3 seconds after launch.

**✨ 新功能**: 现在包含示例数据生成工具，可以在虚拟机中直接生成测试用的 Fast-LIO rosbag 数据包！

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

This installs ROS 2 Jazzy, common Fast-LIO dependencies, and builds the bring-up package.

## Prepare Data

### 选项 1: 生成示例数据（推荐用于测试）

容器内已集成数据生成工具，可以快速生成模拟的 Fast-LIO 测试数据：

```bash
# 进入容器
docker compose up -d
docker exec -it fast_lio_training bash

# 在容器内生成示例数据（默认 10 秒数据）
source /ros2_ws/install/setup.bash
ros2 run fast_lio_bringup generate_sample_data

# 或指定输出路径和时长（秒）
ros2 run fast_lio_bringup generate_sample_data /data/my_custom_bag 20.0
```

生成的数据包含：
- `/imu/data` 话题：200 Hz 的 IMU 数据
- `/lidar/points` 话题：10 Hz 的激光雷达点云数据

### 选项 2: 使用真实数据

- 将您的 Fast-LIO rosbag 数据集放入项目根目录的 `bags/` 目录
- 默认启动配置期望 `/data/fast_lio_bag` 路径，所以在 `bags/` 下创建 `fast_lio_bag` 目录，并将 rosbag2 数据库文件（如 `metadata.yaml` 和 `.db3` 文件）放入其中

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

使用生成的示例数据启动：

```bash
ros2 launch fast_lio_bringup fast_lio_bringup.launch.py \
  bag_path:=/data/fast_lio_sample_bag \
  delay_seconds:=3.0 \
  playback_rate:=1.0 \
  loop:=false
```

或使用自定义数据：

```bash
ros2 launch fast_lio_bringup fast_lio_bringup.launch.py \
  bag_path:=/data/fast_lio_bag \
  delay_seconds:=3.0 \
  playback_rate:=1.0 \
  loop:=false
```

启动文件会立即启动 Fast-LIO 节点，并通过 `bag_trigger_node` 在 3 秒后触发 rosbag 播放。

## 快速开始指南

### 方式 1: 使用一键启动脚本（推荐）

**Linux/macOS**:
```bash
chmod +x quick_start.sh
./quick_start.sh
```

**Windows**:
```bash
quick_start.bat
```

### 方式 2: 手动执行完整流程

```bash
# 1. 构建 Docker 镜像
docker compose build

# 2. 启动容器
docker compose up -d

# 3. 进入容器
docker exec -it fast_lio_training bash

# 4. 在容器内生成示例数据
source /ros2_ws/install/setup.bash
ros2 run fast_lio_bringup generate_sample_data

# 5. 启动 Fast-LIO 和自动播放
ros2 launch fast_lio_bringup fast_lio_bringup.launch.py \
  bag_path:=/data/fast_lio_sample_bag
```

## Recording Demonstrations

Use a screen recorder or `ros2 bag info` output to demonstrate functionality. Ensure the video shows:

- Launch command execution.
- 3-second delay before rosbag playback begins.
- Fast-LIO topics publishing (e.g., check via `ros2 topic echo` or RViz).

Submit this project folder along with your demonstration video per training requirements.

