class Node:
    def __init__(self, val = (0,0), prev = None, next = None):
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.hashmap = {}
        self.Left, self.Right = Node(), Node()
        self.Left.next, self.Right.prev = self.Right, self.Left
    def insert(self, node, target):
        node.next, node.prev = target, target.prev
        target.prev.next = node
        target.prev = node
    def remove(self, node):
        prevNode, nextNode = node.prev, node.next
        prevNode.next, nextNode.prev = nextNode, prevNode
    def get(self, key: int) -> int:
        if key not in self.hashmap.keys():
            return -1
        self.remove(self.hashmap[key])
        self.insert(self.hashmap[key], self.Right)
        return self.hashmap[key].val[1]

    def put(self, key: int, value: int) -> None:
        if self.capacity == self.size and key not in self.hashmap.keys():
            LRU = self.Left.next
            self.hashmap.pop(LRU.val[0])
            self.remove(LRU)
        elif key in self.hashmap.keys():
            self.remove(self.hashmap[key])
            self.hashmap.pop(key)
        else:
            self.size += 1
        node = Node((key,value))
        self.insert(node, self.Right)
        self.hashmap[key] = node
            
