#include "ros/ros.h"
#include "my_class_pkg/MyServiceMsg.h"

// 服务回调函数：处理客户端请求
bool serviceCallback(my_class_pkg::MyServiceMsg::Request &req,
                     my_class_pkg::MyServiceMsg::Response &res)
{
  // 核心：响应字段名必须和 .srv 里的 output 一致
  res.output = req.input * 2; 
  ROS_INFO("Received request: input = %ld, Return response: %ld", 
           (long int)req.input, (long int)res.output);
  return true;
}

int main(int argc, char **argv)
{
  // 初始化节点
  ros::init(argc, argv, "ros_server_node");
  ros::NodeHandle nh;

  // 声明服务：话题名 my_service，回调函数 serviceCallback
  ros::ServiceServer service = nh.advertiseService("my_service", serviceCallback);
  ROS_INFO("Service server is ready!");

  // 阻塞等待请求
  ros::spin();
  return 0;
}
