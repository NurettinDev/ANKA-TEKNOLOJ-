#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from example_interfaces.srv import AddTwoInts


def main(args=None):
    rclpy.init(args=args)
    node = Node("add_two_ints_client_node")
    client = node.create_client(AddTwoInts, "add_two_ints")
    while not client.wait_for_service(1.0):
        node.get_logger().warn("Waiting for service...")
#biz burda isteği fırlatıyoruz ve alt satıra geçiyoruz ve Future adında takip nesnesi artık bunu tutacak
#buu sensnen içinde şuları tutuyoruz iş bittti mi done(),ve cevap geldiğinde doldururlacak result()alanı
    request = AddTwoInts.Request()
    request.a = 5
    request.b = 14

    future = client.call_async(request)
    #cevap gelene kadra düğümü canlı tut
    ##eğer normal rclpy.spin() yazsaydın sen ctrl c yapana akadar alat satıra geçmezdi o yüzden işimzi e yaramazdı
    rclpy.spin_until_future_complete(node, future)

    try:
        response = future.result()
        node.get_logger().info(f"{request.a} + {request.b} = {response.sum}")
    except Exception as e:
        node.get_logger().error("Service call failed! %r" % (e,))

    rclpy.shutdown()


if __name__ == "__main__":
    main()