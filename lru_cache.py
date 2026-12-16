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
        self.tail=Node(0,0)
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
    def get(self,key):
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.value
    def  put(self, key ,value):
        if key in self.cache:
            node = self.cache[key]
            node.value=value
            self._remove(node)
            self._add_to_front(node)
            return
        node = Node(key,value)
        self.cache[key]=node
        self._add_to_front(node)
        if len(self.cache)>self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
    def __len__(self):
        return len(self.cache)