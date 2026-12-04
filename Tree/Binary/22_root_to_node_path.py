class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def root_to_node(root, res, node):
    if root is None:
        return False
    res.append(root.val)
    if root.val == node:
        return True
    if root_to_node(root.left, res, node) or root_to_node(root.right, res, node):
        return True
    res.pop()
    return False


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
res = []
node = 3
root_to_node(root, res, node)
print(res)



