1. 首先搭建gazebo+Ros环境
2. 把项目放在catkin_ws/src 文件夹下 并执行catkin_make
3. 使用roslaunch launchball.launch 文件即可在gazebo中看到场景
4. 运行vscode 打开项目，并运行test_MPPI.sh/test_PID.sh 即可实现MOPPI-2D和PID对2D相机伺服舵机的控制（需根据自身环境配置修改路径参数）
5. 运行draw.py 可画出动态误差图