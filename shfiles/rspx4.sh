sudo chmod 777 /dev/ttyACM0 & sleep 2;

ros2 launch realsense2_camera rs_launch.py \
  enable_infra1:=true \
  enable_infra2:=true \
  enable_depth:=true \
  infra_rgb:=false \
& sleep 10;
ros2 launch mavros px4.launch & sleep 10;

ros2 run vins vins_node /home/hanks/ego_planner_ros_jazzy/src/realflight_modules/VINS-Fusion-ROS2/config/fast_drone_250.yaml

wait;