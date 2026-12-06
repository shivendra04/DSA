class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert_in_bst(root, element):
    if root is None:
        return Node(element)
    cur = root
    while True:
        if cur.val<=element:
            if cur.right is not None:
                cur = cur.right
            else:
                cur.right = Node(element)
                break
        else:
            if cur.left is not None:
                cur = cur.left
            else:
                cur.left = Node(element)
                break
    return root


root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

element = 8
print(insert_in_bst(root, element))