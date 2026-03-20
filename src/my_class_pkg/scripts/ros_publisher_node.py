#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

def publisher():
    # 初始化节点
    rospy.init_node('my_publisher', anonymous=True)
    # 创建发布者（话题名 my_topic，消息类型 String，队列大小 10）
    pub = rospy.Publisher('my_topic', String, queue_size=10)
    # 设置发布频率 1Hz
    rate = rospy.Rate(1)

    while not rospy.is_shutdown():
        # 这行必须缩进！属于 while 循环内部
        msg = String()
        msg.data = "Hello, world!"
        pub.publish(msg)
        rospy.loginfo("已发布消息：%s", msg.data)
        rate.sleep()

if __name__ == '__main__':
    try:
        publisher()
    except rospy.ROSInterruptException:
        pass
