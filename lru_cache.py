class Node:
    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.prev=None
        self.next=None
class LRUCache:
    def __init__(self, capacity):
        if capacity <=0:
            raise ValueError("capacity must be a positive number")
        self.capacity=capacity
        self.cache={}
        self.head=Node(0,0)
        self.head.next=self.tail
        self.tail.prev=self.head
    def _remove(self, node):
        node.prev.next=node.next
        node.next.prev=node.prev
    def _add_to_front(self, node):
        node.prev =self.head
        node.next =self.head.next
        self.head.next.prev=node
        self.head.next=node 
        