
cd ~/姓名首字母_ros_class_ws
catkin_make
source ~/.bashrc  # 加载环境变量

## 二、各功能启动指令
### 1. 标准消息C++发布订阅（手动启动）
# 终端1：启动ROS核心
roscore
# 终端2：运行C++发布者节点
rosrun my_class_pkg ros_publisher_node
# 终端3：运行C++订阅者节点
rosrun my_class_pkg ros_subscriber_node

### 2. 标准消息Python发布订阅（手动启动）
# 终端1：启动ROS核心
roscore
# 终端2：运行Python发布者节点
rosrun my_class_pkg ros_publisher_node.py
# 终端3：运行Python订阅者节点
rosrun my_class_pkg ros_subscriber_node.py

### 3. 自定义消息C++发布订阅
# 终端1：roscore
roscore
# 终端2：自定义消息发布者
rosrun my_class_pkg msg_publisher_node
# 终端3：自定义消息订阅者
rosrun my_class_pkg msg_subscriber_node

### 4. 发布订阅Launch文件一键启动（无需单独roscore）
roslaunch my_class_pkg bringup_topic.launch

### 5. 自定义服务C++端运行
# 终端1：roscore
roscore
# 终端2：服务端
rosrun my_class_pkg ros_server_node
# 终端3：客户端
rosrun my_class_pkg ros_client_node

### 6. 自定义服务Python端运行
# 终端1：roscore
roscore
# 终端2：Python服务端
rosrun my_class_pkg ros_server.py
# 终端3：Python客户端
rosrun my_class_pkg ros_client.py

### 7. 自定义动作C++端运行
# 终端1：roscore
roscore
# 终端2：C++动作服务端
rosrun my_class_pkg ros_action_server
# 终端3：C++动作客户端
rosrun my_class_pkg ros_action_client

### 8. 自定义动作Python端运行
# 终端1：roscore
roscore
# 终端2：Python动作服务端
rosrun my_class_pkg ros_action_server.py
# 终端3：Python动作客户端
rosrun my_class_pkg ros_action_client.py

## 三、机器人硬件相关指令
启动机器人硬件通信：
roslaunch upros_bringup bringup_w2a.launch
