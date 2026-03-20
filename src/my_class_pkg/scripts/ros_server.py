#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ROS 自定义服务端 Python 代码（可直接运行）"""
import rospy
# 导入自定义服务消息（确保 .srv 文件已正确编译）
from my_class_pkg.srv import MyServiceMsg, MyServiceMsgResponse

def handle_my_service(req):
    """服务回调函数：处理客户端请求，返回输入的2倍"""
    rospy.loginfo(f"Received service request: input = {req.input}")
    # 构造响应对象，确保字段名和 .srv 文件一致（output）
    response = MyServiceMsgResponse()
    response.output = req.input * 2
    return response

if __name__ == "__main__":
    try:
        # 初始化 ROS 节点
        rospy.init_node("my_service_server_node", anonymous=True)
        # 声明服务：话题名 my_service，服务类型 MyServiceMsg，回调函数 handle_my_service
        service = rospy.Service("my_service", MyServiceMsg, handle_my_service)
        rospy.loginfo("✅ Service server is ready! Waiting for requests...")
        # 阻塞等待请求
        rospy.spin()
    except rospy.ROSInterruptException:
        rospy.logerr("❌ Service server interrupted!")
    except Exception as e:
        rospy.logerr(f"❌ Service server error: {str(e)}")
