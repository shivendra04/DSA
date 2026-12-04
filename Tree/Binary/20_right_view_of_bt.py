from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def right_view(root, level, res):
    if root is None:
        return

    if level == len(res):
        res.append(root.val)

    if root.right:
        right_view(root.right, level+1, res)
    if root.left:
        right_view(root.left, level+1, res)
    

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
res = []
right_view(root,0, res)
print(res)


