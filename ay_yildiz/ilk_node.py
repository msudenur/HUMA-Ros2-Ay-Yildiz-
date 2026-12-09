import rclpy
from rclpy.node import Node


class IlkNode(Node):

    def __init__(self):
        super().__init__('ilk_node')

        self.get_logger().info('Ay Yildiz projesi basladi!')


def main(args=None):
    rclpy.init(args=args)

    node = IlkNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
