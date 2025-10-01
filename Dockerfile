FROM ros:humble-ros-base

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        python3-colcon-common-extensions \
        python3-rosdep \
        ros-humble-rviz2 \
        ros-humble-pcl-ros \
        ros-humble-pcl-conversions \
        ros-humble-rosbag2-storage-default-plugins \
        ros-humble-rosbag2-storage-mcap \
        ros-humble-ros2bag \
        ros-humble-tf2-ros \
        ros-humble-tf-transformations \
        ros-humble-diagnostic-updater \
        build-essential \
        git \
        wget \
        vim \
        bash-completion && \
    rm -rf /var/lib/apt/lists/*

SHELL ["/bin/bash", "-c"]

RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc

WORKDIR /ros2_ws

COPY ros2_ws/src/ ./src/

RUN . /opt/ros/humble/setup.bash && \
    pip3 install --no-cache-dir --upgrade pip && \
    pip3 install --no-cache-dir rosbag2_py && \
    colcon build --symlink-install

RUN echo "source /ros2_ws/install/setup.bash" >> /root/.bashrc

CMD ["bash"]

