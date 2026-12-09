# ROS 2 Ay-Yıldız Gemi Simülasyonu

## Proje Hakkında

Bu proje, ROS 2 ve Gazebo kullanılarak bir gemi modelinin ay-yıldız şeklinde rota çizmesini sağlayan robotik simülasyon uygulamasıdır.

## Kullanılan Teknolojiler

- Ubuntu 20.04
- ROS 2 Foxy
- Gazebo Classic 11
- Python
- RQT
- Matplotlib
- Git ve GitHub

## Proje Özellikleri

- Hilal ve yıldız için iki bağımsız ROS 2 node'u.
- Node'lar arasında servis tabanlı haberleşme.
- RQT üzerinden yıldızın köşelerinde hareket kontrolü.
- Odometry verileriyle koordinat tabanlı hareket kontrolü.
- Kalan mesafenin topic üzerinden anlık yayınlanması.
- Gerçek hareket rotasının Matplotlib ile görselleştirilmesi.
- Launch dosyasıyla node'ların birlikte başlatılması.

## ROS 2 Topics

| Topic | Açıklama |
|---|---|
| /cmd_vel | Hareket komutları |
| /odom | Konum ve yön bilgileri |
| /kalan_mesafe | Kalan rota mesafesi |
| /rota_asama | Aktif çizim aşaması |

## ROS 2 Services

| Service | Açıklama |
|---|---|
| /yildiz_baslat | Hilal tamamlandığında yıldızı başlatır. |
| /yildiz_devam | Yıldızın köşelerinde harekete devam edilmesini sağlar. |

## Simülasyon Sonucu

![Ay-Yıldız Rotası](docs/ay_yildiz_rota.png)

Kırmızı çizgiler hilal ve yıldız rotalarını, gri kesikli çizgi ise iki şekil arasındaki geçiş hareketini göstermektedir.

## Geliştirici

Meryem Sudenur Kuş
