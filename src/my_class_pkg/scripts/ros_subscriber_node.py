#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

# 定义一个接收函数，打印接收的消息
def callback(data):
    # 核心修复：这行必须缩进（4个空格），属于 callback 函数体
    rospy.loginfo(rospy.get_caller_id() + "I heard %s", data.data)

def my_subscriber():
    # 以下代码都要缩进，属于 my_subscriber 函数体
    rospy.init_node('my_subscriber', anonymous=True)
    # 声明一个接收者（订阅 my_topic 话题，回调 callback 函数）
    rospy.Subscriber("my_topic", String, callback)
    # 不断回调（阻塞式，保持节点运行）
    rospy.spin()

if __name__ == '__main__':
    # 缩进，属于主函数判断体
    try:
        # 再缩进，属于 try 代码块
        my_subscriber()
    except rospy.ROSInterruptException:
        # 缩进，属于 except 代码块
        pass
