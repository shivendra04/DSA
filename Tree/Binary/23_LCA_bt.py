class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def lca(root, node1, node2):
    if root is None or root == node1 or root == node2:
        return root
    left = lca(root.left, node1, node2)
    right = lca(root.right, node1, node2)
    if left is None:
        return right
    elif right is None:
        return left
    else:
        return root


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
node1 = root.right
node2 = root.left.left
print(lca(root, node1, node2).val)
