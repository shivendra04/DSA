class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def inorder_successor_in_bst(root, node):
    successor = None
    while root is not None:
        if node.val>=root.val:
            root = root.right
        else:
            successor = root
            root = root.left
    return successor

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)
node = root.right
successor = inorder_successor_in_bst(root, node)
print(successor.val if successor else None)