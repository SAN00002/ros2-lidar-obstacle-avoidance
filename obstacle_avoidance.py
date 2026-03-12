import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class ObstacleAvoidance(Node):

    def __init__(self):
        super().__init__('obstacle_avoidance')

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10)

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10)

    def scan_callback(self, msg):

        front_distance = msg.ranges[0:30] + msg.ranges[330:360]
        min_distance = min(front_distance)

        cmd = Twist()

        if min_distance < 0.6:

            cmd.angular.z = 0.5
            cmd.linear.x = 0.0
            print("Turning")

        else:

            cmd.linear.x = 0.3
            cmd.angular.z = 0.0
            print("path clear!")

        self.publisher.publish(cmd)


def main(args=None):

    rclpy.init(args=args)

    node = ObstacleAvoidance()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
