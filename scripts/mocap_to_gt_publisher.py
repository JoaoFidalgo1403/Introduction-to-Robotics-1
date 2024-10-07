#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import PoseWithCovarianceStamped
from tf.transformations import euler_from_quaternion
import tf2_ros

def mocap_to_gt_publisher():
    rospy.init_node('mocap_to_gt_publisher', anonymous=True)
    gt_pub = rospy.Publisher('/mocap_data', PoseWithCovarianceStamped, queue_size=10)
    tf_buffer = tf2_ros.Buffer()
    tf_listener = tf2_ros.TransformListener(tf_buffer)

    rate = rospy.Rate(60)  # Publish at 1 Hz
    while not rospy.is_shutdown():
        try:
            # Get the transformation from mocap_laser_link to map
            transform = tf_buffer.lookup_transform('map', 'mocap_laser_link', rospy.Time(0), rospy.Duration(1.0))
            pose = PoseWithCovarianceStamped()
            pose.header.stamp = rospy.Time.now()
            pose.header.frame_id = 'map'
            pose.pose.pose.position.x = transform.transform.translation.x
            pose.pose.pose.position.y = transform.transform.translation.y
            pose.pose.pose.position.z = transform.transform.translation.z
            
            # Get the orientation (quaternion to euler)
            orientation_q = (
                transform.transform.rotation.x,
                transform.transform.rotation.y,
                transform.transform.rotation.z,
                transform.transform.rotation.w)
            (roll, pitch, yaw) = euler_from_quaternion(orientation_q)
            pose.pose.pose.orientation.x = transform.transform.rotation.x
            pose.pose.pose.orientation.y = transform.transform.rotation.y
            pose.pose.pose.orientation.z = transform.transform.rotation.z
            pose.pose.pose.orientation.w = transform.transform.rotation.w
            
            # Publish the message
            gt_pub.publish(pose)
        except (tf2_ros.LookupException, tf2_ros.ConnectivityException, tf2_ros.ExtrapolationException):
            continue

        rate.sleep()

if __name__ == '__main__':
    try:
        mocap_to_gt_publisher()
    except rospy.ROSInterruptException:
        pass
