#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ROS Action 客户端（修复所有错误+补全逻辑）"""
import rospy
import actionlib  # 修复你原代码的 actionlib52 错误（删掉52）

# 修复导入语句换行错误（必须写在一行）
from my_class_pkg.msg import MyActionAction, MyActionGoal, MyActionResult, MyActionFeedback

def feedback_cb(feedback):
    """接收服务端进度反馈的回调函数"""
    rospy.loginfo(f"📊 Progress: {feedback.progress}%")

if __name__ == '__main__':
    try:
        # 1. 初始化 ROS 客户端节点
        rospy.init_node('my_action_client', anonymous=True)
        rospy.loginfo("🔍 Waiting for action server 'my_action'...")

        # 2. 创建 Action 客户端对象
        client = actionlib.SimpleActionClient('my_action', MyActionAction)
        
        # 3. 等待服务端启动（超时10秒，避免无限等待）
        client.wait_for_server(rospy.Duration(10))

        # 4. 创建动作目标（修复 goal.object_name 换行/语法错误）
        goal = MyActionGoal()
        goal.object_name = 'world'  # 单独一行，避免和 loginfo 挤在一起
        rospy.loginfo("🚀 Sending goal... (object_name = 'world')")

        # 5. 发送目标，指定反馈回调函数
        client.send_goal(goal, feedback_cb=feedback_cb)

        # 6. 阻塞等待执行结果
        client.wait_for_result()

        # 7. 获取并打印结果
        result = client.get_result()
        if result.success:
            rospy.loginfo("🎉 Action succeeded! (执行成功)")
        else:
            rospy.loginfo("❌ Action failed! (执行失败/被取消)")

    except rospy.ROSException as e:
        # 处理服务端连接超时/未找到的错误
        rospy.logerr(f"❌ Error: Action server 'my_action' not found or timeout! {e}")
    except Exception as e:
        # 处理其他异常，避免程序崩溃
        rospy.logerr(f"❌ Unexpected error: {e}")
