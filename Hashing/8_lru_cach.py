class Node:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRU:

    def __init__(self, capacity):
        self.capacity = capacity
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.dict_map = {}


    def add_node_to_front(self, node):
        temp = self.head.next
        node.next = temp
        node.prev = self.head
        self.head.next = node
        temp.prev = node

    def delete_node(self,node):
        del_node_pre = node.prev
        del_node_next = node.next
        del_node_pre.next = del_node_next
        del_node_next.prev = del_node_pre


    def get(self,key):
        if key not in self.dict_map:
            return -1

        res_node = self.dict_map[key]
        res_val = res_node.val
        del self.dict_map[key]
        self.delete_node(res_node)
        self.add_node_to_front(res_node)
        self.dict_map[key] = self.head.next
        return res_val


    def put(self,key, val):
        if self.capacity <= 0:
            return 
        if key in self.dict_map:
            existing_node = self.dict_map[key]
            existing_node.val = val
            del self.dict_map[key]
            self.delete_node(existing_node)
            self.add_node_to_front(existing_node)
            self.dict_map[key] = existing_node
            return 
        if len(self.dict_map) == self.capacity:
            lru_node = self.tail.prev
            del self.dict_map[lru_node.key]
            self.delete_node(lru_node)
        
        node = Node(key, val)
        self.add_node_to_front(node)
        self.dict_map[key] = node


cache = LRU(2)

cache.put(1, 10)
cache.put(2, 20)
assert cache.get(1) == 10  # Makes key 1 most recently used

cache.put(3, 30)           # Evicts key 2
assert cache.get(2) == -1
assert cache.get(3) == 30

cache.put(1, 15)           # Updates existing key
assert cache.get(1) == 15

zero_capacity_cache = LRU(0)
zero_capacity_cache.put(1, 10)
assert zero_capacity_cache.get(1) == -1

print("LRU tests passed")