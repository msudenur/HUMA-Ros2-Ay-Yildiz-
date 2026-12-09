import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math


class DaireNode(Node):

    def __init__(self):
        super().__init__('daire_node')

        self.publisher_ = self.create_publisher(
            Twist, '/cmd_vel', 10
        )

        self.hiz = 0.5
        self.acisal_hiz = 0.25

        self.sure = 2 * math.pi / self.acisal_hiz

        self.baslangic = self.get_clock().now()

        self.timer = self.create_timer(
            0.1, self.daire_ciz
        )

    def daire_ciz(self):

        gecen_sure = (
            self.get_clock().now() - self.baslangic
        ).nanoseconds / 1e9

        mesaj = Twist()

        if gecen_sure < self.sure:

            mesaj.linear.x = self.hiz
            mesaj.angular.z = self.acisal_hiz

        else:

            mesaj.linear.x = 0.0
            mesaj.angular.z = 0.0

            self.get_logger().info('Daire tamamlandi!')
            self.timer.cancel()

        self.publisher_.publish(mesaj)


def main(args=None):
    rclpy.init(args=args)
    node = DaireNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
