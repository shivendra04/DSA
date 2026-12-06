class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def search_element(root, element):
    if root is None:
        return False
    if root.val == element:
        return True
    if element < root.val:
        return search_element(root.left, element)
    else:
        return search_element(root.right, element)


root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

element = 4
print(search_element(root, element))