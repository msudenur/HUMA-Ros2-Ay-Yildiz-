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
    hilal_noktalari, yildiz_noktalari
)


class HilalNode(Node):

    def __init__(self):
        super().__init__('hilal_node')

        self.publisher_ = self.create_publisher(
            Twist, '/cmd_vel', 10
        )

        self.mesafe_pub = self.create_publisher(
            Float64, '/kalan_mesafe', 10
        )

        self.subscription = self.create_subscription(
            Odometry, '/odom', self.konum_al, 10
        )

        self.client = self.create_client(
            Trigger, '/yildiz_baslat'
        )

        self.noktalar = hilal_noktalari()
        self.yildiz = yildiz_noktalari()

        self.index = 0
        self.konum = None

        self.timer = self.create_timer(
            0.05, self.hilal_ciz
        )
        self.asama_pub = self.create_publisher(
            String, '/rota_asama', 10
        )

    def konum_al(self, mesaj):

        self.konum = konum_oku(mesaj)

    def hilal_ciz(self):

        if self.konum is None:
            return

        x, y, yaw = self.konum

        if self.index >= len(self.noktalar):

            self.publisher_.publish(Twist())

            if not self.client.service_is_ready():
                return

            self.get_logger().info(
                'Hilal tamamlandi!'
            )

            self.future = self.client.call_async(
                Trigger.Request()
            )

            self.future.add_done_callback(
                self.cevap_al
            )

            self.timer.cancel()
            return
        asama = String()
        asama.data = 'hilal'
        self.asama_pub.publish(asama)

        hx, hy = self.noktalar[self.index]

        mesaj, ulasildi = hedefe_git(
            x, y, yaw, hx, hy
        )

        self.publisher_.publish(mesaj)

        if ulasildi:
            self.index += 1

        kalan = kalan_mesafe(
            x, y, self.noktalar, self.index
        )

        son_x, son_y = self.noktalar[-1]

        kalan += kalan_mesafe(
            son_x, son_y, self.yildiz, 0
        )

        veri = Float64()
        veri.data = kalan

        self.mesafe_pub.publish(veri)

    def cevap_al(self, future):

        try:
            cevap = future.result()
            self.get_logger().info(cevap.message)

        except Exception as hata:
            self.get_logger().error(str(hata))


def main(args=None):

    rclpy.init(args=args)
    node = HilalNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
