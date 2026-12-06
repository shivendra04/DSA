class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def inorder_predesessor_in_bst(root, node):
    predesessor = None
    while root is not None:
        if node.val>root.val:
            predesessor = root
            root = root.right
        else:
            root = root.left
    return predesessor

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)
node = root.right
predesessor = inorder_predesessor_in_bst(root, node)
print(predesessor.val if predesessor else None)