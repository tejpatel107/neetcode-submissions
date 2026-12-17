class Node:

    def __init__(self, key=0, value=0):
        self.key = key
        self.val = value
        self.prevNode = None
        self.nextNode = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = { }
        self.cap = capacity
        self.left = Node()
        self.right = Node()
        self.left.nextNode = self.right
        self.right.prevNode = self.left

    def insert(self, node):
        prev, nxt = self.right.prevNode, self.right
        prev.nextNode = nxt.prevNode = node
        node.nextNode , node.prevNode = nxt, prev

    def remove(self,node):
        prev, nxt = node.prevNode, node.nextNode
        prev.nextNode, nxt.prevNode = nxt, prev 

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val 
        return -1

    def put(self, key: int, value: int) -> None:
        
        if (key in self.cache):
            self.remove(self.cache[key])
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key])

        if (len(self.cache) > self.cap):
            lru = self.left.nextNode
            self.remove(self.left.nextNode)
            del self.cache[lru.key]
