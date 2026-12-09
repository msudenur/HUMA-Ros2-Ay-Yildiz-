import math
from geometry_msgs.msg import Twist


def aci_duzelt(aci):
    return math.atan2(
        math.sin(aci),
        math.cos(aci)
    )

def hedefe_git(x, y, yaw, hedef_x, hedef_y):

    mesaj = Twist()

    dx = hedef_x - x
    dy = hedef_y - y

    mesafe = math.hypot(dx, dy)

    if mesafe < 0.025:
        return mesaj, True

    hedef_aci = math.atan2(dy, dx)

    aci_hatasi = aci_duzelt(hedef_aci - yaw)

    mesaj.angular.z = max(
        -0.8, min(0.8, 2.5 * aci_hatasi)
    )

    if abs(aci_hatasi) < 0.08:

        mesaj.linear.x = min(
            0.4, 1.5 * mesafe
        )

    return mesaj, False



def konum_oku(mesaj):

    p = mesaj.pose.pose.position
    q = mesaj.pose.pose.orientation

    yaw = math.atan2(
        2 * (q.w * q.z + q.x * q.y),
        1 - 2 * (q.y ** 2 + q.z ** 2)
    )

    return p.x, p.y, yaw


def kalan_mesafe(x, y, noktalar, index):

    if index >= len(noktalar):
        return 0.0

    hx, hy = noktalar[index]

    toplam = math.hypot(hx - x, hy - y)

    for i in range(index, len(noktalar) - 1):

        x1, y1 = noktalar[i]
        x2, y2 = noktalar[i + 1]

        toplam += math.hypot(x2 - x1, y2 - y1)

    return toplam
