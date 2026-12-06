import sys
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def bst_helper(root, min_ele, max_ele):
    if root is None:
        return True
    if root.val>=max_ele or root.val <= min_ele:
        return False
    return bst_helper(root.left, min_ele, root.val) and bst_helper(root.right, root.val, max_ele)

def check_valid_bst(root):
    return bst_helper(root, -sys.maxsize, sys.maxsize)
    
    
    

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

print(check_valid_bst(root))