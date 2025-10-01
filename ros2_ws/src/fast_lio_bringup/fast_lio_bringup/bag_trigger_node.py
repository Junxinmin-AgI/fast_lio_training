import os
import subprocess
import threading
from typing import Optional, List

import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import ParameterDescriptor
from rcl_interfaces.msg import ParameterType


class BagTriggerNode(Node):
    """Node that waits for a configurable delay then starts rosbag playback."""

    def __init__(self) -> None:
        super().__init__('bag_trigger_node')

        self.declare_parameter('bag_path', '/data/fast_lio_bag')
        self.declare_parameter('delay_seconds', 3.0)
        self.declare_parameter('playback_rate', 1.0)
        self.declare_parameter('loop', False)
        self.declare_parameter(
            'extra_args',
            [],
            ParameterDescriptor(type=ParameterType.PARAMETER_STRING_ARRAY)
        )

        self._bag_path = self.get_parameter('bag_path').get_parameter_value().string_value
        self._delay = self.get_parameter('delay_seconds').get_parameter_value().double_value
        self._rate = self.get_parameter('playback_rate').get_parameter_value().double_value
        self._loop = self.get_parameter('loop').get_parameter_value().bool_value

        extra_args_param = self.get_parameter('extra_args').get_parameter_value()
        self._extra_args = list(extra_args_param.string_array_value)

        if not os.path.exists(self._bag_path):
            self.get_logger().warn(
                f'Bag path {self._bag_path} does not exist yet, continuing; ensure it is mounted before playback.'
            )

        self.get_logger().info(
            f'Configured to start playback of {self._bag_path} after {self._delay:.1f}s delay '
            f'at {self._rate}x speed'
        )

        self._timer = self.create_timer(self._delay, self._start_playback, callback_group=None)
        self._spawned = False

    def _build_command(self) -> List[str]:
        cmd = ['ros2', 'bag', 'play', self._bag_path, '--rate', str(self._rate), '--clock']
        if self._loop:
            cmd.append('--loop')
        cmd.extend(self._extra_args)
        return cmd

    def _start_playback(self) -> None:
        if self._spawned:
            return
        self._spawned = True
        self.destroy_timer(self._timer)
        command = self._build_command()
        self.get_logger().info('Executing: ' + ' '.join(command))

        def run_command() -> None:
            try:
                subprocess.run(command, check=True)
            except subprocess.CalledProcessError as exc:
                self.get_logger().error(f'rosbag play failed with {exc.returncode}')

        thread = threading.Thread(target=run_command, daemon=True)
        thread.start()


def main(args: Optional[List[str]] = None) -> None:
    rclpy.init(args=args)
    node = BagTriggerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('Bag trigger interrupted by user.')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

