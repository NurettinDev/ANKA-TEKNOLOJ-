#!/usr/bin/env python3
# Yukarıdaki (Shebang) satırı her zaman 1. satırda olmalı; Linux'a dosyayı Python 3 ile açmasını söyler.

# ros2'nin ça lışabilmesini sağlayan ana kütüphanemiz
import rclpy
# Node sınıfını buradan içeri aktarıyoruz
from rclpy.node import Node

def main(args=None):
    # her ros2 python node'unun başlangıç adımı
    rclpy.init(args=args)
    # python_test adında node'u oluşturuyoruz (isimde boşluk olamaz)
    node = Node("python_test")
    # print yerine ros2'nin kendi yazdırma şeyini kullanıyoruz
    node.get_logger().info("merhaba ROS2")

    rclpy.shutdown()

if __name__ == "__main__":
    main()