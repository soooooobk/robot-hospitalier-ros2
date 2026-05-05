#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math

class WalkNode(Node):
    def __init__(self):
        super().__init__('walk_node')
        self.pub = self.create_publisher(JointState, '/joint_states', 10)
        self.t = 0.0
        self.timer = self.create_timer(0.05, self.step)
        self.get_logger().info('Walk node OK')

    def step(self):
        self.t += 0.05
        c = math.sin(self.t * 1.2)
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = [
            'torso_to_left_leg',
            'torso_to_right_leg',
            'left_leg_to_foot',
            'right_leg_to_foot',
            'torso_to_left_arm',
            'torso_to_right_arm',
            'left_arm_to_forearm',
            'right_arm_to_forearm',
            'torso_to_head',
        ]
        msg.position = [
            float(0.4 * c),
            float(-0.4 * c),
            float(max(0.0, 0.25 * c)),
            float(max(0.0, -0.25 * c)),
            float(-0.35 * c),
            float(0.35 * c),
            float(0.05 * abs(c)),
            float(0.05 * abs(c)),
            float(0.04 * math.sin(self.t * 0.4)),
        ]
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = WalkNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
