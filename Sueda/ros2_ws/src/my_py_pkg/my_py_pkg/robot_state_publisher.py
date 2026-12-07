#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from example_interfaces.msg import String
#bunu kendimiz ekstradan kullanacağımız kütüphane olara
#seçtiğimiz için package.xml dosyasına bunu depends olarak eklememiz gerek
#yani example_interfaces kütüphanesini ekleyeceğiz
class RobotStatePublisherNode(Node):
    #constructorımız
    def __init__(self):
        super().__init__("robot_state_publisher")
        self.robot_name="suedas_robot"
        self.publisher_ =self.create_publisher(String,"state_publisher",10)
                                               #bu kısımda(mesaj tipi,"adı",buffer hızı)
                                                #buffer hızı kaç tane verinin birikmesinin benim için sorun olmayacağı anlamına geliyor

        self.timer_ =  self.create_timer(0.5,self.publish_state)                                  
        self.get_logger().info("robot state has been started")                           #burda da (zaman,callback fonksiyonu)
    def publish_state(self) :
        msg  =String()
        msg.data=f"cano this is{self.robot_name}from venus"
        #veriyiasıl yayınlamamızı sağlayan kısım
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = RobotStatePublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()