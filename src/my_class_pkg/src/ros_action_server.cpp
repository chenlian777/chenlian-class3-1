#include <ros/ros.h>
#include <actionlib/server/simple_action_server.h>
#include <my_class_pkg/MyActionAction.h>
#include <ros/rate.h>  // 新增：Rate 头文件

class MyActionServer {
protected:
    ros::NodeHandle nh_;
    actionlib::SimpleActionServer<my_class_pkg::MyActionAction> as_;
    std::string action_name_;
    my_class_pkg::MyActionFeedback feedback_;
    my_class_pkg::MyActionResult result_;

public:
    MyActionServer(std::string name) :
        as_(nh_, name, boost::bind(&MyActionServer::executeCB, this, _1), false),
        action_name_(name) {  // 修复：把 action_name_ 移到初始化列表里
        as_.start();
    }

    ~MyActionServer(void) {}

    void executeCB(const my_class_pkg::MyActionGoalConstPtr &goal) {
        ros::Rate r(1);
        bool success = true;

        // 执行动作
        for (int i = 1; i <= 10; i++) {
            if (as_.isPreemptRequested() || !ros::ok()) {
                ROS_INFO("%s: Preempted", action_name_.c_str());
                as_.setPreempted();
                success = false;
                break;
            }

            feedback_.progress = i * 10;
            ROS_INFO("%s: Executing, progress = %f", action_name_.c_str(), feedback_.progress);
            as_.publishFeedback(feedback_);
            r.sleep();
        }

        // 发送结果
        if (success) {
            result_.success = true;
            ROS_INFO("%s: Succeeded", action_name_.c_str());
            as_.setSucceeded(result_);
        }
    }
};

int main(int argc, char **argv) {
    ros::init(argc, argv, "my_action_server");
    MyActionServer server("my_action");
    ros::spin();
    return 0;
}
