import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    pkg_share = get_package_share_directory('cafe_robot_simulation')
    nav2_bringup_share = get_package_share_directory('nav2_bringup')

    map_file = os.path.join(pkg_share, 'maps', 'cafe_map.yaml')
    params_file = os.path.join(pkg_share, 'params', 'nav2_params.yaml')

    # nav2_bringup'ın hazır bringup_launch.py'si: map_server, amcl, planner_server,
    # controller_server, behavior_server ve bt_navigator'ı kendi lifecycle_manager'larıyla
    # birlikte ayağa kaldırır. 'slam' argümanını vermiyoruz (varsayılan False), bu yüzden
    # canlı SLAM yerine az önce kaydettiğimiz statik haritayla + amcl ile lokalizasyon yapar.
    nav2_bringup = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav2_bringup_share, 'launch', 'bringup_launch.py')
        ),
        launch_arguments={
            'map': map_file,
            'params_file': params_file,
            'use_sim_time': 'true'
        }.items()
    )

    return LaunchDescription([nav2_bringup])
