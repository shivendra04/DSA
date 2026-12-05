class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def children_sum_property(root):
    if root is None:
        return
    child_sum = 0
    if root.left:
        child_sum += root.left.val
    if root.right:
        child_sum += root.right.val

    if child_sum>=root.val:
        root.val = child_sum
    else:
        if root.left:
            root.left.val = root.val
        if root.right:
            root.right.val = root.val
    if root.left:
        children_sum_property(root.left)
    if root.right:
        children_sum_property(root.right)

    tot = 0
    if root.left:
        tot += root.left.val
    if root.right:
        tot += root.right.val
    if root.left or root.right:
        root.val = tot


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

children_sum_property(root)

print("root->:",root.val)
print("root->left->:",root.left.val)
print("root->right->:",root.right.val)
print("root->left->left->:",root.left.left.val)
print("root->left->right->:",root.left.right.val)
