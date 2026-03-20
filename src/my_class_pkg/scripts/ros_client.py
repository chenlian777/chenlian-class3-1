#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ROS 自定义服务客户端 Python 代码（直接运行，无需修改）"""
import rospy
from my_class_pkg.srv import MyServiceMsg  # 导入自定义服务类型

if __name__ == "__main__":
    # 初始化 ROS 客户端节点
    rospy.init_node("my_service_client", anonymous=True)
    
    try:
        # 1. 阻塞等待服务启动（避免服务未就绪时调用失败）
        rospy.loginfo("Waiting for service 'my_service'...")
        rospy.wait_for_service("my_service", timeout=10)  # 超时10秒，避免无限等待
        
        # 2. 创建服务客户端代理
        client = rospy.ServiceProxy("my_service", MyServiceMsg)
        
        # 3. 发送请求（直接传参数 2，和你原代码一致）
        rospy.loginfo("Sending request: input = 2")
        resp = client(2)  # 简化写法，等价于 client.call(2)
        
        # 4. 打印响应结果（确保字段名和 .srv 里的 output 一致）
        rospy.loginfo("✅ Service response: output = %d", resp.output)
        
    except rospy.ROSException as e:
        # 处理服务超时/未找到的情况
        rospy.logerr("❌ Service 'my_service' not found or timeout: %s", e)
    except rospy.ServiceException as e:
        # 处理服务调用失败的情况
        rospy.logerr("❌ Service call failed: %s", e)
    except Exception as e:
        # 兜底处理其他异常，避免程序崩溃
        rospy.logerr("❌ Unexpected error: %s", e)
