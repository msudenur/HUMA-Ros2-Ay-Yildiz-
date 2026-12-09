# HUMA - ROS 2 Ay-Yıldız Gemi Simülasyonu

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


## Kurulum ve Çalıştırma

### 1. Sistem Gereksinimleri

- Ubuntu 20.04
- ROS 2 Foxy
- Gazebo Classic 11
- Python 3
- Colcon
- RQT
- Matplotlib
- Git

ROS 2 Foxy kurulum rehberi:
https://docs.ros.org/en/foxy/Installation/Ubuntu-Install-Debians.html

### 2. Gerekli Paketlerin Kurulumu

ROS 2 Foxy kurulduktan sonra aşağıdaki komutları çalıştırın:

```bash
sudo apt update
sudo apt install git gazebo11 ros-foxy-gazebo-ros-pkgs \
ros-foxy-rqt ros-foxy-rqt-service-caller \
python3-colcon-common-extensions python3-matplotlib
```

### 3. Projenin İndirilmesi

```bash
mkdir -p ~/ay_yildiz_ws/src
cd ~/ay_yildiz_ws/src

git clone https://github.com/msudenur/HUMA-Ros2-Ay-Yildiz-.git ay_yildiz
```

### 4. Workspace Derleme

```bash
source /opt/ros/foxy/setup.bash

cd ~/ay_yildiz_ws
colcon build --symlink-install
source install/setup.bash
```

### 5. Gazebo Simülasyonunu Başlatma

Terminal 1:

```bash
source /opt/ros/foxy/setup.bash
ros2 launch gazebo_ros gazebo.launch.py gui:=true
```

Grafik arayüzü olmadan çalıştırmak için `gui:=false` kullanılabilir.

### 6. Gemi Modelini Simülasyona Ekleme

Terminal 2:

```bash
source /opt/ros/foxy/setup.bash

ros2 run gazebo_ros spawn_entity.py \
-entity ay_yildiz_ship \
-file ~/ay_yildiz_ws/src/ay_yildiz/models/ay_yildiz_ship/model.sdf
```

### 7. ROS 2 Node'larını Başlatma

Terminal 3:

```bash
source /opt/ros/foxy/setup.bash
source ~/ay_yildiz_ws/install/setup.bash

ros2 launch ay_yildiz ay_yildiz.launch.py
```

Hilal çizimi otomatik olarak başlar. Hilal tamamlandığında yıldız node'una servis üzerinden başlangıç sinyali gönderilir.

### 8. Kalan Mesafeyi Takip Etme

Terminal 4:

```bash
source /opt/ros/foxy/setup.bash
ros2 topic echo /kalan_mesafe
```

Rota tamamlandığında kalan mesafe değeri 0.0 olur.

### 9. RQT Üzerinden Servis Kullanımı

Terminal 5:

```bash
source /opt/ros/foxy/setup.bash
rqt
```

- Plugins > Services > Service Caller menüsünü açın.
- /yildiz_devam servisini seçin.
- Gemi yıldızın köşelerinde durduğunda Call butonuna basın.
- Yıldız tamamlanana kadar işlemi tekrarlayın.

### 10. Rota Görselleştirme

Çizim tamamlandıktan sonra launch terminalinde Ctrl+C ile node'ları durdurun.

Rota node'u, odometry verilerini kullanarak geminin izlediği gerçek rotayı Matplotlib ile görselleştirir.

## Projenin Çalışma Mantığı

1. Hilal node'u hedef koordinatları takip eder.
2. Hilal tamamlandığında yıldız node'una servis isteği gönderilir.
3. Gemi yıldızın başlangıç noktasına ilerler.
4. Yıldız çizimi sırasında köşelerde servis isteği beklenir.
5. Kalan mesafe sürekli olarak yayınlanır.
6. Gerçek hareket rotası kaydedilir ve görselleştirilir.

## Sürüm Notu

Proje Ubuntu 20.04, ROS 2 Foxy ve Gazebo Classic 11 ortamında geliştirilmiştir. Bu ROS 2 ve Gazebo sürümlerinin resmi destek süreleri sona ermiştir. Farklı sürümlerde uyumluluk düzenlemeleri gerekebilir.

## Geliştirici

Meryem Sudenur Kuş
