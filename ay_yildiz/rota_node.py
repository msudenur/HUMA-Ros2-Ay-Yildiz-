import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from std_msgs.msg import String
import matplotlib.pyplot as plt


class RotaNode(Node):

    def __init__(self):

        super().__init__('rota_node')

        self.asama = 'hilal'

        self.rotalar = {
            'hilal': [[], []],
            'gecis': [[], []],
            'yildiz': [[], []]
        }

        self.create_subscription(
            Odometry, '/odom', self.konum_al, 10
        )

        self.create_subscription(
            String, '/rota_asama', self.asama_al, 10
        )

        self.get_logger().info(
            'Rota kaydediliyor...'
        )

    def asama_al(self, mesaj):

        if mesaj.data in self.rotalar:
            self.asama = mesaj.data

    def konum_al(self, mesaj):

        p = mesaj.pose.pose.position

        self.rotalar[self.asama][0].append(p.x)
        self.rotalar[self.asama][1].append(p.y)

    def rota_ciz(self):

        plt.figure(figsize=(10, 7))

        plt.plot(
            *self.rotalar['hilal'],
            color='red',
            label='Hilal'
        )

        plt.plot(
            *self.rotalar['gecis'],
            color='gray',
            linestyle='--',
            label='Gecis'
        )

        plt.plot(
            *self.rotalar['yildiz'],
            color='red',
            label='Yildiz'
        )

        plt.title('Ay-Yildiz Gemi Rotasi')
        plt.xlabel('X (metre)')
        plt.ylabel('Y (metre)')
        plt.axis('equal')
        plt.grid(True)
        plt.legend()

        plt.savefig(
            '/home/sude/ay_yildiz_rota.png',
            dpi=300
        )

        plt.show()


def main(args=None):

    rclpy.init(args=args)
    node = RotaNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        node.rota_ciz()

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
