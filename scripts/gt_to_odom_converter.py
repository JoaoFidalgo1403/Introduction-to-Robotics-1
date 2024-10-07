#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import PoseWithCovarianceStamped
from nav_msgs.msg import Odometry

def pose_to_odom(pose_msg):
    odom_msg = Odometry()
    odom_msg.header = pose_msg.header
    odom_msg.pose = pose_msg.pose

    # You may need to set the twist fields to zero or compute them if available.
    odom_msg.twist.twist.linear.x = 0
    odom_msg.twist.twist.linear.y = 0
    odom_msg.twist.twist.angular.z = 0

    # Publish the converted message
    odom_pub.publish(odom_msg)

if __name__ == '__main__':
    rospy.init_node('pose_to_odom_converter')

    # Subscriber to the PoseWithCovarianceStamped topic
    rospy.Subscriber('/mocap_data', PoseWithCovarianceStamped, pose_to_odom)

    # Publisher to the Odometry topic
    odom_pub = rospy.Publisher('/gt_odom', Odometry, queue_size=10)

    rospy.spin()
