#!/usr/bin/env python3

import rospy
import cv2
import numpy as np
import time
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class ImageSplitter:
    def __init__(self):
        rospy.init_node('image_splitter', anonymous=True)
        self.bridge = CvBridge()
        
        # 创建4个发布器，分别对应4张分割的图像
        self.pub_1 = rospy.Publisher('/oak_ffc_4p/split_image_1', Image, queue_size=10)
        self.pub_2 = rospy.Publisher('/oak_ffc_4p/split_image_2', Image, queue_size=10)
        self.pub_3 = rospy.Publisher('/oak_ffc_4p/split_image_3', Image, queue_size=10)
        self.pub_4 = rospy.Publisher('/oak_ffc_4p/split_image_4', Image, queue_size=10)
        
        # 订阅拼接图像话题
        rospy.Subscriber('/oak_ffc_4p/assemble_image', Image, self.image_callback)
        
        rospy.loginfo("图像分割节点已启动，订阅 /oak_ffc_4p/assemble_image 话题...")
        
    def image_callback(self, msg):
        # t1=time.time()
        """图像回调函数"""
        # try:
            # 将ROS图像消息转换为OpenCV格式
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        
        # 检查图像尺寸
        # height, width = cv_image.shape[:2]
        # rospy.loginfo(f"接收到图像，分辨率: {width} x {height}")
        
        # if width != 5120 or height != 720:
        #     rospy.logwarn(f"图像尺寸不符合预期 (720x5120)，实际尺寸: {height}x{width}")
        #     return
        
        # 将720x5120图像分割成4张1280x720的图像
        # 假设图像是水平排列的4个摄像头画面
        # split_width = width // 4  # 每张图的宽度 = 5120 / 4 = 1280
        split_width = 1280  # 每张图的宽度 = 5120 / 4 = 1280
        
        # 分割图像
        img_1 = cv_image[:, 0:split_width]                    # 第1张: 0-1279
        img_2 = cv_image[:, split_width:2*split_width]        # 第2张: 1280-2559  
        img_3 = cv_image[:, 2*split_width:3*split_width]      # 第3张: 2560-3839
        img_4 = cv_image[:, 3*split_width:4*split_width]      # 第4张: 3840-5119
        
        # 将OpenCV图像转换为ROS图像消息并发布
        # self.publish_image(img_1, self.pub_1, "split_image_1")
        self.publish_image(img_2, self.pub_2, "split_image_2")
        # self.publish_image(img_3, self.pub_3, "split_image_3")
        # self.publish_image(img_4, self.pub_4, "split_image_4")
        
        # rospy.loginfo("成功分割并发布4张图像")
        # t2=time.time()
        # rospy.logwarn(t2-t1)
        # except Exception as e:
        #     rospy.logerr(f"处理图像时出错: {e}")
    
    def publish_image(self, cv_image, publisher, topic_name):
        """发布单张图像"""
        try:
            # 将OpenCV图像转换为ROS图像消息
            ros_image = self.bridge.cv2_to_imgmsg(cv_image, encoding='bgr8')
            
            # 设置时间戳和帧ID
            ros_image.header.stamp = rospy.Time.now()
            ros_image.header.frame_id = topic_name
            
            # 发布图像
            publisher.publish(ros_image)
            
        except Exception as e:
            rospy.logerr(f"发布图像 {topic_name} 时出错: {e}")

if __name__ == '__main__':
    try:
        splitter = ImageSplitter()
        rospy.spin()
    except rospy.ROSInterruptException:
        rospy.loginfo("图像分割节点被中断")
