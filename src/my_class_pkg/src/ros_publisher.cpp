#include <ros/ros.h>
#include <std_msgs/String.h>

int main(int argc, char **argv)
{
    // 初始化 ROS 节点
    ros::init(argc, argv, "my_publisher");
    // 创建节点句柄
    ros::NodeHandle nh;
    // 定义一个发布者对象（话题名 my_topic，队列大小 10）
    ros::Publisher pub = nh.advertise<std_msgs::String>("my_topic", 10);
    // 定义 ros 频率，每隔 1 秒发布一次
    ros::Rate rate(1.0);

    // 节点运行循环（ros::ok() 保证节点正常运行）
    while (ros::ok())
    {
        // 创建消息对象并填充数据
        std_msgs::String msg;
        msg.data = "Hello, world!";
        
        // 发布消息
        pub.publish(msg);
        
        // 核心新增：打印发布的内容到终端
        ROS_INFO("已发布消息到 my_topic：%s", msg.data.c_str());
        
        // 按设定频率休眠（1秒）
        rate.sleep();
    }
    return 0;
}
