#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ROS Action 服务端（修复语法错误+补全所有逻辑）"""
import rospy
import actionlib
# 注意：导入语句要写在一行，修复你原代码的换行错误
from my_class_pkg.msg import MyActionAction, MyActionGoal, MyActionResult, MyActionFeedback

class MyActionServer(object):
    def __init__(self, name):
        # 初始化 Action 服务端
        self._action_name = name
        self._as = actionlib.SimpleActionServer(
            self._action_name, 
            MyActionAction, 
            execute_cb=self.executeCB, 
            auto_start=False
        )
        self._as.start()  # 启动服务端
        self._feedback = MyActionFeedback()  # 反馈对象
        self._result = MyActionResult()      # 结果对象
        rospy.loginfo(f"✅ Action Server [{self._action_name}] started! Waiting for goals...")

    def executeCB(self, goal):
        """Action 执行回调函数（修复 break51 语法错误）"""
        r = rospy.Rate(1)  # 1Hz，每秒执行一次
        success = True

        # 模拟动作执行（1-10 循环，共10秒）
        for i in range(1, 11):
            # 检查是否被客户端取消请求
            if self._as.is_preempt_requested():
                rospy.loginfo(f"⚠️ {self._action_name}: Preempted (被取消)")
                self._as.set_preempted()
                success = False
                break  # 修复你原代码的 break51 错误（删掉51）

            # 更新进度反馈
            self._feedback.progress = i * 10  # 进度 10%、20%...100%
            rospy.loginfo(f"📊 {self._action_name}: Executing, progress = {self._feedback.progress}%")
            self._as.publish_feedback(self._feedback)  # 发布反馈
            r.sleep()  # 等待1秒

        # 执行完成，发送结果
        if success:
            self._result.success = True
            rospy.loginfo(f"✅ {self._action_name}: Succeeded (执行成功)")
            self._as.set_succeeded(self._result)

if __name__ == '__main__':
    # 初始化 ROS 节点
    rospy.init_node('my_action_server_node')
    # 创建 Action 服务端（服务名：my_action）
    server = MyActionServer('my_action')
    # 阻塞保持节点运行
    rospy.spin()
