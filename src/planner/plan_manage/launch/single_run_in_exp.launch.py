from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    drone_id = "0"
    obj_num = "10"
    # 使用你测试过的高频里程计话题
    odometry_topic = "/imu_propagate" 

    # --- 1. 声明所有缺失的参数 (彻底解决 Configuration does not exist 报错) ---
    arg_declarations = [
        # 地图大小
        DeclareLaunchArgument('map_size_x', default_value='100.0'),
        DeclareLaunchArgument('map_size_y', default_value='50.0'),
        DeclareLaunchArgument('map_size_z', default_value='3.0'),
        # 规划参数
        DeclareLaunchArgument('planning_horizon', default_value='6.0'),
        DeclareLaunchArgument('max_vel', default_value='0.5'),
        DeclareLaunchArgument('max_acc', default_value='6.0'),
        DeclareLaunchArgument('flight_type', default_value='1'),
        DeclareLaunchArgument('use_distinctive_trajs', default_value='False'),
        # 相机参数
        DeclareLaunchArgument('camera_pose_topic', default_value='nouse1'),
        DeclareLaunchArgument('depth_topic', default_value='/camera/camera/depth/image_rect_raw'),
        DeclareLaunchArgument('cloud_topic', default_value='nouse2'),
        DeclareLaunchArgument('cx', default_value='321.04638671875'),
        DeclareLaunchArgument('cy', default_value='243.44969177246094'),
        DeclareLaunchArgument('fx', default_value='387.229248046875'),
        DeclareLaunchArgument('fy', default_value='387.229248046875'),
        # 航点参数 (重点：补全之前报错缺失的 point 部分)
        DeclareLaunchArgument('point_num', default_value='1'),
        DeclareLaunchArgument('point0_x', default_value='2.0'),
        DeclareLaunchArgument('point0_y', default_value='0.0'),
        DeclareLaunchArgument('point0_z', default_value='1.0'),
        DeclareLaunchArgument('point1_x', default_value='0.0'),
        DeclareLaunchArgument('point1_y', default_value='0.0'),
        DeclareLaunchArgument('point1_z', default_value='0.0'),
        DeclareLaunchArgument('point2_x', default_value='0.0'),
        DeclareLaunchArgument('point2_y', default_value='0.0'),
        DeclareLaunchArgument('point2_z', default_value='0.0'),
        DeclareLaunchArgument('point3_x', default_value='0.0'),
        DeclareLaunchArgument('point3_y', default_value='0.0'),
        DeclareLaunchArgument('point3_z', default_value='0.0'),
        DeclareLaunchArgument('point4_x', default_value='0.0'),
        DeclareLaunchArgument('point4_y', default_value='0.0'),
        DeclareLaunchArgument('point4_z', default_value='0.0'),
    ]

    # --- 1. 补全 odom_visualization 节点 (解决 TF 断裂问题的关键) ---
    odom_visual_node = Node(
        package='odom_visualization',
        executable='odom_visualization',
        name='odom_visualization',
        parameters=[{
            'fixed_frame': 'world',      # 父系
            'target_frame': 'base_link'  # 子系，必须对应 VINS 修改后的 ID
        }],
        remappings=[
            ('/odom', odometry_topic),   # 将 VINS 的里程计输入给可视化节点
        ]
    )

    # --- 2. 修正静态 TF ---
    # map 和 world 通常在单机实验中是重合的，保留即可
    static_tf_node = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name="map_to_world_bridge",
        arguments=['0', '0', '0', '0', '0', '0', 'map', 'world']
    )

    # --- 3. 轨迹服务节点 ---
    traj_server_node = Node(
        package='ego_planner',
        executable='traj_server',
        output='screen',
        name="drone_"+drone_id+"_traj_server",
        remappings=[
            ('planning/bspline', "/drone_"+drone_id+"_planning/bspline"),
            ('/odom_world', odometry_topic),
        ],
        parameters=[{'traj_server/time_forward': 1.0}]
    )

    # --- 4. 包含高级参数 Launch ---
    advanced_param_launch = os.path.join(get_package_share_directory('ego_planner'), "launch",'advanced_param_exp.launch.py')
    included_launch_advanced_param = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(advanced_param_launch),
        launch_arguments={
            'drone_id': drone_id,
            'map_size_x_': LaunchConfiguration('map_size_x'),
            'map_size_y_': LaunchConfiguration('map_size_y'),
            'map_size_z_': LaunchConfiguration('map_size_z'),
            'odom_world': odometry_topic,
            'obj_num_set': obj_num,
            'camera_pose_topic': LaunchConfiguration('camera_pose_topic'),
            'depth_topic': LaunchConfiguration('depth_topic'),
            'cloud_topic': LaunchConfiguration('cloud_topic'),
            'cx': LaunchConfiguration('cx'),
            'cy': LaunchConfiguration('cy'),
            'fx': LaunchConfiguration('fx'),
            'fy': LaunchConfiguration('fy'),
            'max_vel': LaunchConfiguration('max_vel'),
            'max_acc': LaunchConfiguration('max_acc'),
            'planning_horizon': LaunchConfiguration('planning_horizon'),
            'use_distinctive_trajs': LaunchConfiguration('use_distinctive_trajs'),
            'flight_type': LaunchConfiguration('flight_type'),
            'point_num': LaunchConfiguration('point_num'),
            'point0_x': LaunchConfiguration('point0_x'),
            'point0_y': LaunchConfiguration('point0_y'),
            'point0_z': LaunchConfiguration('point0_z'),
            'point1_x': LaunchConfiguration('point1_x'),
            'point1_y': LaunchConfiguration('point1_y'),
            'point1_z': LaunchConfiguration('point1_z'),
            'point2_x': LaunchConfiguration('point2_x'),
            'point2_y': LaunchConfiguration('point2_y'),
            'point2_z': LaunchConfiguration('point2_z'),
            'point3_x': LaunchConfiguration('point3_x'),
            'point3_y': LaunchConfiguration('point3_y'),
            'point3_z': LaunchConfiguration('point3_z'),
            'point4_x': LaunchConfiguration('point4_x'),
            'point4_y': LaunchConfiguration('point4_y'),
            'point4_z': LaunchConfiguration('point4_z'),
            "name_of_ego_planner_node": "drone_"+drone_id+"_ego_planner_node",
            'planning/bspline': '/drone_'+drone_id+'_planning/bspline',
            'planning/data_display': '/drone_'+drone_id+'_planning/data_display',
            'grid_map/odom': odometry_topic,
            'grid_map/depth': LaunchConfiguration('depth_topic'),
            'grid_map/cloud': LaunchConfiguration('cloud_topic'),
            'grid_map/pose': 'nouse1',
        }.items()
    )

    ld = LaunchDescription()
    for arg in arg_declarations:
        ld.add_action(arg)
    ld.add_action(static_tf_node)
    ld.add_action(odom_visual_node)
    ld.add_action(included_launch_advanced_param)
    ld.add_action(traj_server_node)

    return ld