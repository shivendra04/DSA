from collections import deque
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_parent_link(root, parent, parent_map):
    if root is None:
        return
    parent_map[root] = parent
    build_parent_link(root.left, root, parent_map)
    build_parent_link(root.right, root, parent_map)


def node_at_distance_k(root, target_node, k):
    if root is None:
        return [] 
    
    parent_map = {}
    build_parent_link(root, None, parent_map)
    dq = deque([(target_node, 0)])
    visited = {target_node}
    results = []
    if target_node not in parent_map:
        return []
    while dq:
        node, distance = dq.popleft()
        if distance == k:
            results.append(node.val) 
            continue
        for neigh in (node.left, node.right, parent_map[node]):
            if neigh and neigh not in visited:
                dq.append((neigh, distance+1))
                visited.add(neigh)
    return results

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
target_node = root.left.left
k = 2

print(node_at_distance_k(root, target_node, k))
