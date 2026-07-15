Tabii ki, doğrudan konuya giren, GitHub profilinde harika duracak Türkçe ve sade bir `README.md` hazırladım. Bunu projenin ana klasörüne (`cafe_robot_ws`) doğrudan kaydedebilirsin:

---

# Otonom Kafe Servis Robotu ve Filo Yönetim Simülasyonu

Bu depo, kapalı alan servis ortamları için tasarlanmış, fiziksel donanıma ihtiyaç duymayan otonom mobil robot (AMR) simülasyon projesini barındırır. Proje; **ROS2 Humble**, **Gazebo**, **Nav2** ve WebSocket üzerinden haberleşen **Web/Ses tabanlı yönetim arayüzünü** bir araya getirir.

Ana amaç hiçbir donanıma sahip olmadan alt seviye robotik algoritmaları (SLAM, rotalama, lokalizasyon) ile modern web ve ses teknolojilerinin entegrasyonunu temiz bir mimariyle göstermektir.

---

## 📥 Kurulum ve Başlangıç

### Gereksinimler

ROS2 Humble ve Gazebo'yu sisteminize kurun. Gerekli navigasyon ve köprü paketlerini yüklemek için:

```bash
sudo apt update
sudo apt install ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-rosbridge-suite

```

### Derleme

Çalışma alanını (workspace) klonlayın ve derleyin:

```bash
cd ~/Desktop/cafe_robot_ws
colcon build --symlink-install
source install/setup.bash

```

### Çalıştırma

Gazebo simülasyonunu ve robotu başlatmak için:

```bash
ros2 launch cafe_robot_simulation simulation.launch.py

```
# cafe_robot_simulation
