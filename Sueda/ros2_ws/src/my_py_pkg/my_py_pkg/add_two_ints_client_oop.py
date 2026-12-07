#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from example_interfaces.srv import AddTwoInts
from functools import partial
#partial ne işime yarar-> fonskiyonu daha çalıştırmadan parametrelerini doldurup
#sana yeni bir fonksiyon paketi üretir.
#future.add_done_callback()  metodu için kullandık
#normalde bu metot bir parametreyle çalışır.Partial mevcut fonksiyon bilinen deerlerini yani a ve b yi
#içine gömüp sadece eksik olan parametreyi bekleyen yeni bir fonksiyon nesnesi oluşturur



class AddTwoIntsClientNode(Node):

    def __init__(self):
        super().__init__("add_two_ints_client")
        self.call_add_two_ints_client(5,6)

    def call_add_two_ints_client(self, a, b):
        client = self.create_client(AddTwoInts, "add_two_ints")
        while not client.wait_for_service(1.0):
            self.get_logger().warn("Waiting for service: add_two_ints")

        request = AddTwoInts.Request()
        request.a = a
        request.b = b

        future = client.call_async(request)
        future.add_done_callback(partial(self.callback_call_add_two_ints,a=a,b=b))

    def callback_call_add_two_ints(self, future, a, b):
        try:
            response = future.result()
            self.get_logger().info(f"{a} + {b} = {response.sum}")
            # main() içindeki 'node' değişkeni bu metodun kapsamı dışındadır.
# Bu sınıf zaten bir Node olduğu için metotlara 'self' (nesnenin kendi referansı) üzerinden erişiriz.
        except Exception as e:
            self.get_logger().error("Service call failed! %r" % (e,))


def main(args=None):
    rclpy.init(args=args)
    node = AddTwoIntsClientNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()