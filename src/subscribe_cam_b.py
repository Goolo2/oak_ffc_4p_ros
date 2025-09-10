#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class CamBSubscriber:
    def __init__(self):
        rospy.init_node('cam_b_subscriber', anonymous=True)
        self.bridge = CvBridge()
        
        # 订阅CAM_B话题
        rospy.Subscriber('/oak_ffc_4p/CAM_B', Image, self.image_callback)
        
        rospy.loginfo("开始订阅 /oak_ffc_4p/CAM_B 话题...")
        
    def image_callback(self, msg):
        """图像回调函数"""
        try:
            # 打印图像分辨率
            rospy.loginfo(f"图像分辨率: {msg.width} x {msg.height}")
            rospy.loginfo(f"图像编码: {msg.encoding}")
            
        except Exception as e:
            rospy.logerr(f"处理图像时出错: {e}")

if __name__ == '__main__':
    try:
        subscriber = CamBSubscriber()
        rospy.spin()
    except rospy.ROSInterruptException:
        rospy.loginfo("节点被中断")