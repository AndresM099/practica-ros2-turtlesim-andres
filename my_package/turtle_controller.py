#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_srvs.srv import Trigger
import math

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        
        # Estado inicial
        self.mode = 'manual'  # manual, circles_cw, circles_ccw, trajectory
        self.trajectory_point = 0
        self.points = [(2.0, 2.0), (8.0, 2.0), (5.0, 8.0)]  # 3 puntos triángulo
        
        # Publishers y services
        self.cmd_vel_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.mode_srv = self.create_service(
            Trigger, '/change_mode', self.change_mode_callback)
        
        # Timer de control (10Hz)
        self.timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('🧵 Turtle Controller iniciado - Modo MANUAL')
        self.get_logger().info('📋 Modos: manual, circles_cw, circles_ccw, trajectory')
    
    def change_mode_callback(self, request, response):
        # Cambio simple: cada llamada alterna modos
        modos = ['manual', 'circles_cw', 'circles_ccw', 'trajectory']
        idx = modos.index(self.mode) + 1 if self.mode in modos else 0
        self.mode = modos[idx % 4]
        self.trajectory_point = 0  # Reset trayectoria
        
        response.success = True
        response.message = f'Nuevo modo: {self.mode.upper()}'
        self.get_logger().info(f'🔄 Modo cambiado: {self.mode.upper()}')
        return response
    
    def control_loop(self):
        if self.mode == 'manual':
            return  # No publicar nada
        
        twist = Twist()
        
        if self.mode == 'circles_cw':
            twist.linear.x = 1.0
            twist.angular.z = 1.0  # Horario
        
        elif self.mode == 'circles_ccw':
            twist.linear.x = 1.0
            twist.angular.z = -1.0  # Antihorario
        
        elif self.mode == 'trajectory':
            # Trayectoria 3 puntos
            target_x, target_y = self.points[self.trajectory_point]
            # Simulación simple: alternar velocidad
            if self.trajectory_point % 2 == 0:
                twist.linear.x = 1.0
                twist.angular.z = 0.5
            else:
                twist.linear.x = 0.8
                twist.angular.z = -0.5
            
            # Cambiar punto cada 5 seg (simulado)
            if int(rclpy.time.Time().nanoseconds / 1e9) % 10 < 5:
                self.trajectory_point = (self.trajectory_point + 1) % 3
        
        self.cmd_vel_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
