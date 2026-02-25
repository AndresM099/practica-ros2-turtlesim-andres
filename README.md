# Práctica Final ROS2 - Control Turtlesim
**Andrés M - Ingeniería Electrónica**  
*Sopo, Cundinamarca - Febrero 2026*

[![ROS2 Jazzy](https://img.shields.io/badge/ROS2-Jazzy-blue.svg)](https://docs.ros.org/en/jazzy/index.html)

## Objetivos cumplidos
- [x] **Manual**: Control externo libre (teleop/rqt)
- [x] **Círculos**: Horario y antihorario
- [x] **Trayectoria**: 3 puntos autónomos
- [x] **Servicio**: `/change_mode` (Trigger)

##Instalación rápida
```bash
mkdir -p ~/my_ws/src
cd ~/my_ws
git clone https://github.com/andresmedrano221/practica-ros2-turtlesim.git
colcon build --symlink-install
source install/setup.bash
##Demo
T1: ros2 run turtlesim turtlesim_node
T2: ros2 run practica_ros2_turtlesim turtle_controller  
T3: ros2 run turtlesim turtle_teleop_key  # MANUAL
T4: rqt  # Services → /change_mode → CALL (modos)
