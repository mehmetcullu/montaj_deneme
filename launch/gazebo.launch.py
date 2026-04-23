import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, AppendEnvironmentVariable # Burayı güncelledik
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():

    # Paketin share dizini (Örn: install/ika_montaj/share/ika_montaj)
    pkg_path = get_package_share_directory('ika_montaj')
    
    # Gazebo'nun model://ika_montaj yolunu bulabilmesi için bir üst dizini (share) göstermeliyiz
    workspace_share_dir = os.path.abspath(os.path.join(pkg_path, '..'))
    
    urdf_file = os.path.join(pkg_path, 'urdf', 'ika_montaj.urdf')

    # --- Gazebo Mesh Yollarını Tanımlama ---
    # Bu iki satır Gazebo'ya .STL dosyalarını nerede arayacağını söyler
    set_gz_path = AppendEnvironmentVariable('GZ_SIM_RESOURCE_PATH', workspace_share_dir)
    set_ign_path = AppendEnvironmentVariable('IGN_GAZEBO_RESOURCE_PATH', workspace_share_dir)

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')
        ]),
        launch_arguments={'gz_args': 'empty.sdf -r'}.items()
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': open(urdf_file).read(),
            'use_sim_time': True
        }]
    )

    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'ika_montaj',
            '-z', '0.5'
        ],
        output='screen'
    )

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'],
        output='screen'
    )

    return LaunchDescription([
        set_gz_path,             # 1. Yolları ekle
        set_ign_path,            # 2. Yolları ekle
        gazebo,                  # 3. Gazebo'yu başlat
        bridge,                  # 4. Saati bağla
        robot_state_publisher,   # 5. URDF'i yayınla
        spawn_entity,            # 6. Robotu spawn et
    ])