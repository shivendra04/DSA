class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def check_symmetry(left, right):
    if left is None or right is None:
        return left is right
    if left.val!=right.val:
        return False
    return check_symmetry(left.left, right.right) and check_symmetry(left.right, right.left)
 

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
print(check_symmetry(root.left, root.right))



