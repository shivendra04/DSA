class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def find_floor(root, element):
    floor = -1
    while root:
        if root.val == element:
            floor = root.val
            return floor

        if element<root.val:
            root = root.left
        else:
            floor = root.val
            root =root.right

    return floor

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

element = 6
print(find_floor(root, element))