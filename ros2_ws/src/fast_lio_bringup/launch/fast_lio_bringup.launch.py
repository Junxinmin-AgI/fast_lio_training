from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    bag_path_arg = DeclareLaunchArgument(
        'bag_path',
        default_value='/data/fast_lio_bag',
        description='Path to rosbag2 dataset for Fast-LIO input.'
    )
    delay_arg = DeclareLaunchArgument(
        'delay_seconds',
        default_value='3.0',
        description='Delay before rosbag playback starts.'
    )
    playback_rate_arg = DeclareLaunchArgument(
        'playback_rate',
        default_value='1.0',
        description='Playback rate for rosbag.'
    )
    loop_arg = DeclareLaunchArgument(
        'loop',
        default_value='false',
        description='Whether to loop rosbag playback.'
    )

    fast_lio_node = Node(
        package='fast_lio',
        executable='fast_lio_node',
        name='fast_lio',
        output='screen',
        parameters=[{'use_sim_time': True}],
    )

    bag_trigger_node = Node(
        package='fast_lio_bringup',
        executable='bag_trigger_node',
        name='bag_trigger_node',
        output='screen',
        parameters=[
            {
                'bag_path': LaunchConfiguration('bag_path'),
                'delay_seconds': LaunchConfiguration('delay_seconds'),
                'playback_rate': LaunchConfiguration('playback_rate'),
                'loop': LaunchConfiguration('loop'),
            }
        ]
    )

    return LaunchDescription([
        bag_path_arg,
        delay_arg,
        playback_rate_arg,
        loop_arg,
        fast_lio_node,
        bag_trigger_node,
    ])

