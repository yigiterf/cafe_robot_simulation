import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Paket yolunu alıyoruz
    pkg_share = get_package_share_directory('cafe_robot_simulation')
    
    # URDF dosyasının yolunu belirliyoruz
    urdf_file = os.path.join(pkg_share, 'urdf', 'cafe_robot.urdf')
    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    # 1. Robot State Publisher Düğümü (URDF modelini ROS2'ye tanıtır)
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc}]
    )

    # 2. Boş Gazebo Dünyasını Başlatma (ROS2 Gazebo paketinden hazır launch dosyasını çağırıyoruz)
    gazebo_share = get_package_share_directory('gazebo_ros')
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_share, 'launch', 'gazebo.launch.py')
        )
    )

    # 3. Robotu Gazebo İçinde Canlandırma (Spawn) Düğümü
    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'cafe_robot', '-z', '0.1'],
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher,
        gazebo,
        spawn_robot
    ])

