#include "ros/ros.h"
#include "my_class_pkg/MyServiceMsg.h"
#include <cstdlib>  // atoll 函数需要

int main(int argc, char **argv)
{
  // 初始化节点
  ros::init(argc, argv, "ros_client_node");

  // 检查输入参数：必须传一个整数
  if (argc != 2)
  {
    ROS_INFO("Usage: ros_client_node [input_number]");
    return 1;
  }

  ros::NodeHandle nh;
  // 创建服务客户端：连接 my_service 服务
  ros::ServiceClient client = nh.serviceClient<my_class_pkg::MyServiceMsg>("my_service");

  // 构造请求
  my_class_pkg::MyServiceMsg srv;
  srv.request.input = atoll(argv[1]);  // 把输入参数转成 long int

  // 调用服务
  if (client.call(srv))
  {
    // 核心：响应字段名必须和 .srv 里的 output 一致
    ROS_INFO("Service response: %ld", (long int)srv.response.output);
  }
  else
  {
    ROS_ERROR("Failed to call service my_service!");
    return 1;
  }

  return 0;
}
