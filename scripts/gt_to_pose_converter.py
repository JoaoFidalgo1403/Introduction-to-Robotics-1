#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import PoseWithCovarianceStamped

def gt_to_pose(gt_msg):
    # Create a PoseWithCovarianceStamped message
    pose_msg = PoseWithCovarianceStamped()
    pose_msg.header = gt_msg.header
    pose_msg.pose = gt_msg.pose

    # Publish the converted message to the /pose topic
    pose_pub.publish(pose_msg)

if __name__ == '__main__':
    rospy.init_node('gt_to_pose_converter')

    # Subscriber to the Ground Truth topic (for example, /mocap_data)
    rospy.Subscriber('/mocap_data', PoseWithCovarianceStamped, gt_to_pose)

    # Publisher to the PoseWithCovarianceStamped topic (for EKF)
    pose_pub = rospy.Publisher('/pose', PoseWithCovarianceStamped, queue_size=10)

    rospy.spin()
