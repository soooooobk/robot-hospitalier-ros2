#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math
import subprocess
import json

class WalkGzNode(Node):
    def __init__(self):
        super().__init__('walk_gz_node')
        self.timer = self.create_timer(0.05, self.walk)
        self.t = 0.0
        self.get_logger().info('Walk GZ node démarré !')

    def walk(self):
        self.t += 0.05
        cycle = math.sin(self.t * 1.5)

        joints = {
            'torso_to_left_leg': 0.4 * cycle,
            'torso_to_right_leg': -0.4 * cycle,
            'left_leg_to_foot': max(0, 0.3 * math.sin(self.t * 1.5)),
            'right_leg_to_foot': max(0, -0.3 * math.sin(self.t * 1.5)),
            'torso_to_left_arm': -0.3 * cycle,
            'torso_to_right_arm': 0.3 * cycle,
        }

        for joint, pos in joints.items():
            cmd = f'gz service -s /world/hospital/set_model_state --reqtype gz.msgs.Model --reptype gz.msgs.Boolean --timeout 100 --req \'name: "hospital_robot" joint_state {{ name: "{joint}" position: {pos:.4f} }}\''
            subprocess.Popen(cmd, shell=True,
                           stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)

def main(args=None):
    rclpy.init(args=args)
    node = WalkGzNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
