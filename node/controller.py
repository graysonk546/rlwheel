
import rospy
from std_msgs.msg import Float64
import pandas as pd
import numpy as np

from test_package.test_module import func

def talker():
    pub = rospy.Publisher("/rlwheel/wheel_velocity_controller/command", Float64)
    rospy.init_node('talker', anonymous=True)
    rate = rospy.Rate(10) # 1hz

    vels = 5 * np.sin(np.arange(0.0,2*np.pi,0.01))
    pointer = 0

    while not rospy.is_shutdown():

        if pointer >= len(vels):
            pointer = 0

        vel = vels[pointer]
        pub.publish(vel)
        pointer += 1
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass