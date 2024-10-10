#!/usr/bin/env python3

import rospy
from nav_msgs.msg import Odometry, Path
from geometry_msgs.msg import PoseStamped

class OdomToPath:
    def __init__(self):
        # Initialize the node
        rospy.init_node('odom_to_path_node', anonymous=True)

        # Create a publisher for the path
        self.path_pub = rospy.Publisher('/odom_path', Path, queue_size=10)

        # Create a subscriber to the odometry topic
        self.odom_sub = rospy.Subscriber('/odom', Odometry, self.odom_callback)

        # Initialize the path message
        self.path = Path()
        self.path.header.frame_id = "odom"  # Set the frame of the path (usually "odom" or "map")

    def odom_callback(self, msg):
        # Convert odometry message to PoseStamped for the path
        pose = PoseStamped()
        pose.header = msg.header  # Keep the same timestamp and frame as the odometry message
        pose.pose = msg.pose.pose  # Copy the pose from the odometry

        # Append the pose to the path
        self.path.poses.append(pose)

        # Set the path header
        self.path.header.stamp = rospy.Time.now()

        # Publish the path
        self.path_pub.publish(self.path)

    def run(self):
        # Keep the node running
        rospy.spin()

if __name__ == '__main__':
    try:
        # Create an instance of the OdomToPath class
        odom_to_path = OdomToPath()

        # Run the node
        odom_to_path.run()

    except rospy.ROSInterruptException:
        pass
