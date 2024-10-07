#!/usr/bin/env python3

import rospy
from nav_msgs.msg import Path
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import Header
from geometry_msgs.msg import PoseWithCovarianceStamped

class GroundTruthPathPublisher:
    def __init__(self):
        self.path = Path()
        self.path.header.frame_id = "map" 
        self.path_pub = rospy.Publisher('/ground_truth_path', Path, queue_size=10)
        
        # Subscribe to the mocap_data topic
        rospy.Subscriber('/mocap_data', PoseWithCovarianceStamped, self.mocap_callback)

    def mocap_callback(self, msg):
        pose = PoseStamped()
        pose.header = msg.header  
        pose.pose = msg.pose.pose  
        self.path.poses.append(pose)
        self.path.header.stamp = msg.header.stamp  
        
        # Publish path
        self.path_pub.publish(self.path)

if __name__ == '__main__':
    rospy.init_node('ground_truth_path_node')
    gt_publisher = GroundTruthPathPublisher()
    rospy.spin()
