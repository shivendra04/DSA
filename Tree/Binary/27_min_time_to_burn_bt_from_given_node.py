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


def min_time_to_burn_tree(root,target_node):
    if root is None:
        return 0 
    
    parent_map = {}
    time = 0
    build_parent_link(root, None, parent_map)
    dq = deque([target_node])
    visited = {target_node}

    while dq:
        level_size = len(dq)
        for _ in range(level_size):
            node = dq.popleft()
            for neigh in (node.left, node.right, parent_map[node]):
                if neigh and neigh not in visited:
                    dq.append(neigh)
                    visited.add(neigh)
        if dq:
            time += 1
    return time

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

target_node = root.left.left


print(min_time_to_burn_tree(root,target_node))
