#!/usr/bin/env python3
"""
生成模拟的 Fast-LIO 测试数据
用于在没有实际传感器数据时进行测试
"""

import os
import sys
import math
from typing import Optional

import rclpy
from rclpy.node import Node
from rclpy.serialization import serialize_message
from sensor_msgs.msg import Imu, PointCloud2, PointField
from std_msgs.msg import Header
import rosbag2_py


class SampleDataGenerator(Node):
    """生成模拟 IMU 和 LiDAR 数据的节点"""

    def __init__(self):
        super().__init__('sample_data_generator')
        self.get_logger().info('初始化示例数据生成器...')

    def generate_imu_message(self, timestamp_sec: float) -> Imu:
        """生成一条 IMU 消息"""
        msg = Imu()
        msg.header.stamp.sec = int(timestamp_sec)
        msg.header.stamp.nanosec = int((timestamp_sec - int(timestamp_sec)) * 1e9)
        msg.header.frame_id = 'imu_link'
        
        # 模拟静态 IMU 数据（带轻微噪声）
        t = timestamp_sec
        msg.orientation.x = 0.0
        msg.orientation.y = 0.0
        msg.orientation.z = 0.0
        msg.orientation.w = 1.0
        
        msg.angular_velocity.x = 0.01 * math.sin(t)
        msg.angular_velocity.y = 0.01 * math.cos(t)
        msg.angular_velocity.z = 0.005 * math.sin(t * 0.5)
        
        msg.linear_acceleration.x = 0.05 * math.sin(t * 2)
        msg.linear_acceleration.y = 0.05 * math.cos(t * 2)
        msg.linear_acceleration.z = 9.81  # 重力加速度
        
        return msg

    def generate_pointcloud_message(self, timestamp_sec: float) -> PointCloud2:
        """生成一条点云消息（模拟激光雷达扫描）"""
        msg = PointCloud2()
        msg.header.stamp.sec = int(timestamp_sec)
        msg.header.stamp.nanosec = int((timestamp_sec - int(timestamp_sec)) * 1e9)
        msg.header.frame_id = 'lidar_link'
        
        # 定义点云字段 (x, y, z, intensity)
        msg.fields = [
            PointField(name='x', offset=0, datatype=PointField.FLOAT32, count=1),
            PointField(name='y', offset=4, datatype=PointField.FLOAT32, count=1),
            PointField(name='z', offset=8, datatype=PointField.FLOAT32, count=1),
            PointField(name='intensity', offset=12, datatype=PointField.FLOAT32, count=1),
        ]
        
        msg.height = 1
        msg.width = 1000  # 1000 个点
        msg.is_bigendian = False
        msg.point_step = 16
        msg.row_step = msg.point_step * msg.width
        msg.is_dense = True
        
        # 生成环形扫描点云
        import struct
        points_data = bytearray()
        for i in range(msg.width):
            angle = 2 * math.pi * i / msg.width
            radius = 5.0 + 2.0 * math.sin(timestamp_sec + angle * 3)
            height_var = 0.5 * math.cos(angle * 5)
            
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            z = height_var
            intensity = 100.0 + 50.0 * math.sin(angle)
            
            points_data.extend(struct.pack('ffff', x, y, z, intensity))
        
        msg.data = bytes(points_data)
        return msg

    def generate_bag(self, output_path: str, duration_sec: float = 10.0):
        """
        生成 rosbag2 数据包
        
        Args:
            output_path: 输出路径
            duration_sec: 录制时长（秒）
        """
        self.get_logger().info(f'开始生成 rosbag 数据到: {output_path}')
        self.get_logger().info(f'持续时间: {duration_sec} 秒')
        
        # 创建输出目录
        os.makedirs(output_path, exist_ok=True)
        
        # 创建 rosbag writer
        storage_options = rosbag2_py.StorageOptions(
            uri=output_path,
            storage_id='mcap'
        )
        
        converter_options = rosbag2_py.ConverterOptions(
            input_serialization_format='cdr',
            output_serialization_format='cdr'
        )
        
        writer = rosbag2_py.SequentialWriter()
        writer.open(storage_options, converter_options)
        
        # 创建话题
        imu_topic = rosbag2_py.TopicMetadata(
            name='/imu/data',
            type='sensor_msgs/msg/Imu',
            serialization_format='cdr'
        )
        
        lidar_topic = rosbag2_py.TopicMetadata(
            name='/lidar/points',
            type='sensor_msgs/msg/PointCloud2',
            serialization_format='cdr'
        )
        
        writer.create_topic(imu_topic)
        writer.create_topic(lidar_topic)
        
        # 生成数据
        imu_rate = 200  # 200 Hz
        lidar_rate = 10  # 10 Hz
        
        start_time = 0.0
        current_time = start_time
        
        imu_interval = 1.0 / imu_rate
        lidar_interval = 1.0 / lidar_rate
        
        next_imu_time = start_time
        next_lidar_time = start_time
        
        total_imu_msgs = 0
        total_lidar_msgs = 0
        
        while current_time < start_time + duration_sec:
            # 生成 IMU 数据
            if current_time >= next_imu_time:
                imu_msg = self.generate_imu_message(current_time)
                timestamp_ns = int(current_time * 1e9)
                writer.write(
                    '/imu/data',
                    serialize_message(imu_msg),
                    timestamp_ns
                )
                next_imu_time += imu_interval
                total_imu_msgs += 1
            
            # 生成 LiDAR 数据
            if current_time >= next_lidar_time:
                pc_msg = self.generate_pointcloud_message(current_time)
                timestamp_ns = int(current_time * 1e9)
                writer.write(
                    '/lidar/points',
                    serialize_message(pc_msg),
                    timestamp_ns
                )
                next_lidar_time += lidar_interval
                total_lidar_msgs += 1
            
            # 推进时间到下一个事件
            current_time = min(next_imu_time, next_lidar_time)
            
            # 显示进度
            if total_imu_msgs % 400 == 0:
                progress = (current_time - start_time) / duration_sec * 100
                self.get_logger().info(f'进度: {progress:.1f}%')
        
        del writer
        
        self.get_logger().info('=== 数据生成完成 ===')
        self.get_logger().info(f'IMU 消息数: {total_imu_msgs}')
        self.get_logger().info(f'LiDAR 消息数: {total_lidar_msgs}')
        self.get_logger().info(f'输出路径: {output_path}')


def main(args=None):
    """主函数"""
    rclpy.init(args=args)
    
    generator = SampleDataGenerator()
    
    # 默认输出路径
    default_output = '/data/fast_lio_sample_bag'
    duration = 10.0
    
    # 解析命令行参数
    if len(sys.argv) > 1:
        default_output = sys.argv[1]
    if len(sys.argv) > 2:
        duration = float(sys.argv[2])
    
    try:
        generator.generate_bag(default_output, duration)
        generator.get_logger().info('✅ 示例数据生成成功！')
    except Exception as e:
        generator.get_logger().error(f'❌ 生成数据失败: {str(e)}')
        import traceback
        traceback.print_exc()
        return 1
    finally:
        generator.destroy_node()
        rclpy.shutdown()
    
    return 0


if __name__ == '__main__':
    sys.exit(main())

