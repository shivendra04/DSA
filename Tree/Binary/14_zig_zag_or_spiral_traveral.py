from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None



def spiral_traversal(root):
    left_to_right = True
    res = []
    if root is None:
        return res
    dq = deque([root])
    while dq:
        size  = len(dq)
        row = []
        for i in range(size):
            node = dq.popleft()
            if node.left:
                dq.append(node.left)
            if node.right:
                dq.append(node.right)
            row.append(node.val)
        if left_to_right:
            res.append(row)
        else:
            res.append(row[::-1])
        left_to_right = not left_to_right
    return res


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(spiral_traversal(root))


