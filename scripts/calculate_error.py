#!/usr/bin/env python3

import rospy
import rosbag
import sys
import argparse
import numpy
from tf2_ros import Buffer, TransformListener
from rosgraph_msgs.msg import Clock
import matplotlib.pyplot as plt

class TransformHandler():

    def __init__(self, gt_frame, est_frame, max_time_between=0.01):
        self.gt_frame = gt_frame
        self.est_frame = est_frame
        self.frames = [gt_frame, est_frame]

        self.tf_buffer = Buffer(cache_time=rospy.Duration(max_time_between))
        self.__tf_listener = TransformListener(self.tf_buffer)

    def get_transform(self, fixed_frame, target_frame):
        return self.tf_buffer.lookup_transform(target_frame, fixed_frame, rospy.Time(0))

def get_errors(transform):
    tr = transform.transform.translation
    return numpy.linalg.norm([tr.x, tr.y])

# Argument parsing
parser = argparse.ArgumentParser()
parser.add_argument('--gt_frame', help='The child frame of the GT transform', default='mocap_laser_link')
parser.add_argument('--est_frame', help='The child frame of the estimation transform', default='base_scan')
args, unknown = parser.parse_known_args()
gt_frame = args.gt_frame
est_frame = args.est_frame

rospy.init_node('evaluation_node')

if rospy.rostime.is_wallclock():
    rospy.logfatal('You should be using simulated time: rosparam set use_sim_time true')
    sys.exit(1)

rospy.loginfo('Waiting for clock')
rospy.sleep(0.00001)

handler = TransformHandler(gt_frame, est_frame, max_time_between=20)

# Prepare for plotting
plt.ion()  # Interactive mode
plt.figure()
plt.title("Error Over Time")
plt.xlabel("Time (s)")
plt.ylabel("Error (m)")
errors = []
time_stamps = []
start_calculation = 0  # Start calculation after 1500 timesteps
timesteps = 0

rospy.loginfo('Listening to frames and computing error, press Ctrl-C to stop')
sleeper = rospy.Rate(1000)  # 1000 Hz

try:
    while not rospy.is_shutdown():
        try:
            t = handler.get_transform(gt_frame, est_frame)
        except Exception as e:
            rospy.logwarn(e)
            continue
        else:
            eucl = get_errors(t)

            # Only start recording errors after 1500 timesteps
            if timesteps >= start_calculation:
                errors.append(eucl * 100)
                time_stamps.append(timesteps / 100)  # Convert timesteps to seconds

                # Update the plot
                plt.clf()  # Clear the current figure
                plt.plot(time_stamps, errors, label='Error')
                plt.title("Error Over Time")
                plt.xlabel("Time (s)")
                plt.ylabel("Error (cm)")
                plt.xlim(0, 25)  # Set x-axis limit from 0 to 25 seconds
                plt.ylim(0, 20)  # Set y-axis limit from 0 to 10 meters
                plt.legend()
                plt.pause(0.01)  # Pause to allow the plot to update

            timesteps += 1
            sleeper.sleep()

except rospy.exceptions.ROSInterruptException:
    pass
finally:
    plt.ioff()  # Turn off interactive mode
    plt.show()  # Show the plot window
