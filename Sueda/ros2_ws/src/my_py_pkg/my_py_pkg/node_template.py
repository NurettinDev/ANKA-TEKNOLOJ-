#!/usr/bin/env python3
import rclpy
from rclpy.node import Node 

class TemplateNode(Node):#rename

    def __init__(self):
        super().__init__("template_node")#rename 


def main(args=None):

    rclpy.init(args=args)
    node=TemplateNode()#rename
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ =="__main__":
    main()