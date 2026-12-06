import sys
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def lca_in_bst(root, node1, node2):
    if root is None:
        return None
    if root.val == node1.val or root.val == node2.val:
        return root

    if node1.val<root.val and node2.val>root.val:
        return root
    if node1.val<root.val and node2.val <root.val:
        return lca_in_bst(root.left, node1, node2)
    if node1.val>root.val and node2.val > root.val:
        return lca_in_bst(root.right, node1, node2)


    
    
    

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)
node1 = Node(2)
node2 = Node(5)
print(lca_in_bst(root, node1, node2))