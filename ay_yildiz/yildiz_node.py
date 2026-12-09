import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from std_msgs.msg import Float64, String
from std_srvs.srv import Trigger

from ay_yildiz.hareket_kontrol import (
    hedefe_git, konum_oku, kalan_mesafe
)

from ay_yildiz.rota_noktalari import (
    yildiz_noktalari
)


class YildizNode(Node):

    def __init__(self):
        super().__init__('yildiz_node')

        self.publisher_ = self.create_publisher(
            Twist, '/cmd_vel', 10
        )

        self.mesafe_pub = self.create_publisher(
            Float64, '/kalan_mesafe', 10
        )

        self.subscription = self.create_subscription(
            Odometry, '/odom', self.konum_al, 10
        )

        self.baslat_service = self.create_service(
            Trigger,
            '/yildiz_baslat',
            self.yildiz_baslat
        )

        self.devam_service = self.create_service(
            Trigger,
            '/yildiz_devam',
            self.yildiz_devam
        )

        self.noktalar = yildiz_noktalari()

        self.index = 0
        self.konum = None
        self.state = 'bekle'

        self.timer = self.create_timer(
            0.05, self.yildiz_ciz
        )

        self.mesafe_timer = self.create_timer(
            0.5, self.mesafe_yayinla
        )

        self.get_logger().info(
            'Hilalin tamamlanmasi bekleniyor.'
        )
        self.asama_pub = self.create_publisher(
            String, '/rota_asama', 10
        )

    def konum_al(self, mesaj):

        self.konum = konum_oku(mesaj)

    def yildiz_baslat(self, request, response):

        if self.state != 'bekle':

            response.success = False
            response.message = 'Yildiz zaten baslatildi.'
            return response

        self.state = 'gecis'

        response.success = True
        response.message = 'Yildiz baslatildi.'

        return response

    def yildiz_devam(self, request, response):

        if self.state != 'kose_bekle':

            response.success = False
            response.message = 'Robot kosede beklemiyor.'
            return response

        self.state = 'ilerle'

        response.success = True
        response.message = 'Harekete devam ediliyor.'

        return response

    def yildiz_ciz(self):

        if self.konum is None:
            return

        if self.state in (
            'bekle', 'kose_bekle', 'bitti'
        ):
            return

        x, y, yaw = self.konum

        asama = String()

        if self.state == 'gecis':
            asama.data = 'gecis'
        else:
            asama.data = 'yildiz'

        self.asama_pub.publish(asama)

        hx, hy = self.noktalar[self.index]

        mesaj, ulasildi = hedefe_git(
            x, y, yaw, hx, hy
        )

        self.publisher_.publish(mesaj)

        if not ulasildi:
            return

        if self.state == 'gecis':

            self.index = 1
            self.state = 'ilerle'

            self.get_logger().info(
                'Yildizin baslangic noktasina ulasildi.'
            )

            return

        self.index += 1

        if self.index >= len(self.noktalar):

            self.state = 'bitti'

            self.get_logger().info(
                'Yildiz tamamlandi!'
            )

        else:

            self.state = 'kose_bekle'

            self.get_logger().info(
                f'Kose {self.index - 1}: '
                'Servis istegi bekleniyor.'
            )

    def mesafe_yayinla(self):

        if self.konum is None:
            return

        if self.state == 'bekle':
            return

        x, y, yaw = self.konum

        kalan = kalan_mesafe(
            x, y, self.noktalar, self.index
        )

        mesaj = Float64()
        mesaj.data = kalan

        self.mesafe_pub.publish(mesaj)


def main(args=None):

    rclpy.init(args=args)
    node = YildizNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
