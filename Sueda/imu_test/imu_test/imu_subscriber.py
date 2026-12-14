import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Imu


class ImuSubscriber(Node):
    def __init__(self):
        super().__init__('imu_subscriber')
        self.sub = self.create_subscription(
            Imu, '/imu/data', self.callback, qos_profile_sensor_data)
        self.expected_dt = 1.0 / 50.0
        self.tolerance = 0.5          # beklenen periyodun %50'si
        self.last_stamp = None
        self.count = 0
        self.late_count = 0
        self.report_timer = self.create_timer(2.0, self.report)

    def callback(self, msg: Imu):
        stamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        if self.last_stamp is not None:
            dt = stamp - self.last_stamp
            if abs(dt - self.expected_dt) > self.expected_dt * self.tolerance:
                self.late_count += 1
                self.get_logger().warn(f'Duzensiz aralik: dt={dt*1000:.1f} ms')
        self.last_stamp = stamp
        self.count += 1

        if self.count % 25 == 0:  # saniyede 2 kez yazdir
            a = msg.linear_acceleration
            g = msg.angular_velocity
            self.get_logger().info(
                f'acc=({a.x:+.2f}, {a.y:+.2f}, {a.z:+.2f}) '
                f'gyro=({g.x:+.3f}, {g.y:+.3f}, {g.z:+.3f})')

    def report(self):
        self.get_logger().info(
            f'[OZET] alinan: {self.count} | duzensiz aralik: {self.late_count}')


def main(args=None):
    rclpy.init(args=args)
    node = ImuSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        #rclpy.shutdown() kullanmamamın nedenı Ctrl + C sinyali zaten ROS 2'nin kendi sinyal yakalayicisi tarafindan kapatilmissa "context already shutdown" hatasi firlatmasini onlemek icin
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()