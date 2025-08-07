#!/bin/bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.sh
source ~/anaconda3/etc/profile.d/conda.sh
conda activate memflow
export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libtiff.so.5
#python ./script/camera_turret_ball_mppi.py
python ./script/camera_turret_ball_mppi_torch.py
