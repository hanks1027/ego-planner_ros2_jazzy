#编译
# 1. 先编译 quadrotor_msgs 包
colcon build --symlink-install --packages-select quadrotor_msgs

# 2. 加载工作空间环境（关键步骤）
source install/setup.bash

# 3. 再编译整个工作空间
colcon build --symlink-install

#4. 启动仿真
ros2 launch ego_planner single_run_in_sim.launch.py 

#5. 启动实机
sudo chmod 777 /dev/ttyACM0


