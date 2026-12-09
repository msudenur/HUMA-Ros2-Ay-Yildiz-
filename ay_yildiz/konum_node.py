import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry


class KonumNode(Node):

    def __init__(self):
        super().__init__('konum_node')

        self.subscription = self.create_subscription(
            Odometry,
            '/odom',
            self.konum_al,
            10
        )

    def konum_al(self, mesaj):

        x = mesaj.pose.pose.position.x
        y = mesaj.pose.pose.position.y

        self.get_logger().info(
            f'X: {x:.2f}, Y: {y:.2f}',
            throttle_duration_sec=1.0
        )


def main(args=None):
    rclpy.init(args=args)
    node = KonumNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
