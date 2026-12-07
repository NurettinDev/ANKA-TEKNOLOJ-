#!/usr/bin/env python3
import rclpy
from rclpy.node import Node 

from example_interfaces.msg import String

class SatelliteNode(Node):

    def __init__(self):
        super().__init__("satellite")

        self.subscriber_ =self.create_subscription(String,"state_publisher",self.callback_satellite,10)

                   #parantez içindeki ilk ksıma alınacakk mesaj tipi,ikinici kısımda topic ismi,üçüncü kısımda callback fonksiyon,dördüncü ksıımda buffer hızı olacak 


        self.get_logger().info("satellite has been started")#kontrol edebilmemiz için bu kısım constructorın sonunda olması gerek


    def callback_satellite(self,msg):
        self.get_logger().info(msg.data)

def main(args=None):

    rclpy.init(args=args)
    node=SatelliteNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ =="__main__":
    main()