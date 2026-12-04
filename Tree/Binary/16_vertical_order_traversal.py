from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def vertical_traversal(root):
    if root is None:
        return []
    col_dict = dict()
    dq = deque([(root, 0, 0)])
    while dq:
        node, x, y= dq.popleft()
        if x not in col_dict:
            col_dict[x] = [node.val]
        else:
            col_dict[x].append(node.val)
        if node.left:
            dq.append((node.left, x-1, y+1))
        if node.right:
            dq.append((node.right, x+1, y+1))
    res = []
    for sorted_key in sorted(col_dict.keys()):
        res.append(col_dict[sorted_key])
    return res


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(vertical_traversal(root))


