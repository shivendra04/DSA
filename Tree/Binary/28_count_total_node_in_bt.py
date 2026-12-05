from collections import deque
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def find_right_height(root):
    if root is None:
        return 0
    height = 0
    while root:
        height += 1
        root = root.right
    return height


def find_left_height(root):
    if root is None:
        return 0
    height = 0
    while root:
        height += 1
        root = root.left
    return height

def count_nodes(root):
    if root is None:
        return 0
    lh = find_left_height(root)
    rh = find_right_height(root)
    if lh == rh:
        return (1<<lh) - 1
    else:
        return  1 + count_nodes(root.left) + count_nodes(root.right)
    
    

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(count_nodes(root))
