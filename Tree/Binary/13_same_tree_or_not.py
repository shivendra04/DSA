class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def is_same_tree(root1, root2):
    if root1 is None or root2 is None:
        return root1 == root2
    return (root1.val == root2.val) and is_same_tree(root1.left, root2.left) and is_same_tree(root1.right, root2.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(is_same_tree(root, root.left))