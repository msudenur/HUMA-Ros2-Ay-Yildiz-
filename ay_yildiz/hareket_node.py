import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class HareketNode(Node):

    def __init__(self):
        super().__init__('hareket_node')

        self.publisher_ = self.create_publisher(
            Twist, '/cmd_vel', 10
        )

        self.timer = self.create_timer(
            0.1, self.hareket_et
        )

    def hareket_et(self):
        mesaj = Twist()

        mesaj.linear.x = 0.5
        mesaj.angular.z = 0.0

        self.publisher_.publish(mesaj)


def main(args=None):
    rclpy.init(args=args)
    node = HareketNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
