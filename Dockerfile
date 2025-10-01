FROM ros:jazzy-ros-base

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        python3-colcon-common-extensions \
        python3-rosdep \
        ros-jazzy-rviz2 \
        ros-jazzy-pcl-ros \
        ros-jazzy-pcl-conversions \
        ros-jazzy-rosbag2-storage-default-plugins \
        ros-jazzy-rosbag2-storage-mcap \
        ros-jazzy-ros2bag \
        ros-jazzy-tf2-ros \
        ros-jazzy-tf-transformations \
        ros-jazzy-diagnostic-updater \
        ros-jazzy-sensor-msgs \
        ros-jazzy-geometry-msgs \
        build-essential \
        git \
        wget \
        vim \
        bash-completion \
        python3-pip \
        python3-numpy && \
    rm -rf /var/lib/apt/lists/*

SHELL ["/bin/bash", "-c"]

RUN echo "source /opt/ros/jazzy/setup.bash" >> /root/.bashrc

WORKDIR /ros2_ws

COPY ros2_ws/src/ ./src/

RUN . /opt/ros/jazzy/setup.bash && \
    pip3 install --no-cache-dir --upgrade pip && \
    pip3 install --no-cache-dir rosbag2_py && \
    colcon build --symlink-install

RUN echo "source /ros2_ws/install/setup.bash" >> /root/.bashrc

CMD ["bash"]

