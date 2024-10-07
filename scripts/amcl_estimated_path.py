#!/usr/bin/env python3

import rospy
from nav_msgs.msg import Path
from geometry_msgs.msg import PoseStamped
from geometry_msgs.msg import PoseWithCovarianceStamped

class AMCLPathPublisher:
    def __init__(self):
        self.path_pub = rospy.Publisher('/amcl_path', Path, queue_size=10)
        self.path = Path()
        self.path.header.frame_id = "map"

        rospy.Subscriber('/amcl_pose', PoseWithCovarianceStamped, self.pose_callback)

    def pose_callback(self, msg):
        pose = PoseStamped()
        pose.header = msg.header
        pose.pose = msg.pose.pose
        self.path.header.stamp = rospy.Time.now()
        self.path.poses.append(pose)

        self.path_pub.publish(self.path)

if __name__ == '__main__':
    rospy.init_node('amcl_path_publisher')
    AMCLPathPublisher()
    rospy.spin()
