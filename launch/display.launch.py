import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Paketinin adını belirliyoruz
    pkg_name = 'ika_montaj'
    pkg_path = get_package_share_directory(pkg_name)

    # URDF, RViz ve Config (YAML) dosyalarının tam yolları
    urdf_file = os.path.join(pkg_path, 'urdf', 'ika_montaj.urdf')
    rviz_config_file = os.path.join(pkg_path, 'rviz', 'urdf.rviz') # RViz dosya yolunu tam uyumlu hale getirdim
    
    # YAML Config dosyasının yolu (config klasörünün içinde olduğunu varsayıyoruz)
    config_file = os.path.join(pkg_path, 'config', 'joint_names_ika_montaj.yaml')

    # URDF dosyasını okuyoruz
    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    # 1. Robot State Publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc}]
    )

    # 2. Joint State Publisher GUI
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        # Config dosyasını doğrudan düğüme parametre olarak veriyoruz
        parameters=[config_file]
    )

    # 3. RViz2
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])