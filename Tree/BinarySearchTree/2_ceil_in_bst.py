class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def find_ceil(root, element):
    ceil = -1
    while root:
        if root.val == element:
            ceil = root.val
            return ceil

        if element>root.val:
            root = root.right
        else:
            ceil = root.val
            root =root.left

    return ceil



root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

element = 8
print(find_ceil(root, element))