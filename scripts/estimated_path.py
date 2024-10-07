#!/usr/bin/env python3

import rospy
from nav_msgs.msg import Odometry, Path
from geometry_msgs.msg import PoseStamped

path = Path()

def odom_callback(msg):
    global path
    pose = PoseStamped()
    pose.header = msg.header
    pose.pose = msg.pose.pose
    path.poses.append(pose)
    path.header = msg.header
    path_pub.publish(path)

if __name__ == '__main__':
    rospy.init_node('odometry_to_path')
    
    odom_topic = '/odometry/filtered'  # You can set this to /estimated_path or /odometry/filtered
    path_pub = rospy.Publisher('/estimated_path', Path, queue_size=10)
    
    rospy.Subscriber(odom_topic, Odometry, odom_callback)
    rospy.spin()