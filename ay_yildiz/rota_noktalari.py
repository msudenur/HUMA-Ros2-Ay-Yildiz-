import math


def hilal_noktalari():

    noktalar = []

    # Dis yay
    for i in range(49):
        aci = math.radians(60 + i * 5)

        x = 2 * math.cos(aci) - 1
        y = 2 * math.sin(aci) - math.sqrt(3)

        noktalar.append((x, y))

    # Ic yay
    for i in range(1, 37):
        aci = math.radians(270 - i * 5)

        x = math.sqrt(3) * math.cos(aci)
        y = math.sqrt(3) * math.sin(aci) - math.sqrt(3)

        noktalar.append((x, y))

    return noktalar

def yildiz_noktalari():

    noktalar = []

    merkez_x = 3.5
    merkez_y = -math.sqrt(3)

    for i in range(11):

        aci = math.pi + i * math.pi / 5

        if i % 2 == 0:
            r = 2.0
        else:
            r = 2.0 * 0.381966

        x = merkez_x + r * math.cos(aci)
        y = merkez_y + r * math.sin(aci)

        noktalar.append((x, y))

    return noktalar
