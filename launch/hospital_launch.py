from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os

def generate_launch_description():
    urdf_file = os.path.expanduser(
        '~/robot_ws/src/mon_robot/urdf/humanoid.urdf')
    world_file = os.path.expanduser(
        '~/robot_ws/src/mon_robot/worlds/hospital.world')

    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    return LaunchDescription([
        # Gazebo Harmonic
        ExecuteProcess(
            cmd=['gz', 'sim', '-v4', world_file],
            output='screen'
        ),
        # Robot State Publisher
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
            output='screen'
        ),
        # Spawn robot dans Gazebo
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=['-topic', 'robot_description',
                      '-name', 'hospital_robot',
                      '-x', '0', '-y', '0', '-z', '0.0'],
            output='screen'
        ),
        # RViz
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen'
        ),
    ])
