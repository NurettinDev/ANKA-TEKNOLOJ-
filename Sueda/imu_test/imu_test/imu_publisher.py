import math
import random

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Imu


class ImuPublisher(Node):
    def __init__(self):
        super().__init__('imu_publisher')
        #/imu/data topic'ini olusturup Imu mesajlarini bu topic'e yayinlayacak
        self.pub = self.create_publisher(Imu, '/imu/data', qos_profile_sensor_data)
        self.rate_hz = 50.0
        self.timer = self.create_timer(1.0 / self.rate_hz, self.publish_imu)
        self.t = 0.0
        self.get_logger().info(f'IMU publisher basladi ({self.rate_hz} Hz)')

    def publish_imu(self):
        self.t += 1.0 / self.rate_hz
        msg = Imu()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'imu_link'

        # Ivme-> z ekseninde yercekimi + hafif salinim + gurultu
        msg.linear_acceleration.x = 0.5 * math.sin(self.t) + random.gauss(0, 0.02)
        msg.linear_acceleration.y = 0.5 * math.cos(self.t) + random.gauss(0, 0.02)
        msg.linear_acceleration.z = 9.81 + random.gauss(0, 0.02)

        # Acisal hiz 
        msg.angular_velocity.x = 0.1 * math.sin(2 * self.t) + random.gauss(0, 0.005)
        msg.angular_velocity.y = 0.1 * math.cos(2 * self.t) + random.gauss(0, 0.005)
        msg.angular_velocity.z = 0.05 + random.gauss(0, 0.005)

        # Orientasyon bu ornekte yok: ROS konvansiyonu geregi covariance[0] = -1
        msg.orientation_covariance[0] = -1.0

        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = ImuPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
         #rclpy.shutdown() kullanmamamin nedeni Ctrl + C sinyali zaten ROS 2'nin kendi sinyal yakalayicisi tarafindan kapatilmissa "context already shutdown" hatasi firlatmasini onlemek için
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()