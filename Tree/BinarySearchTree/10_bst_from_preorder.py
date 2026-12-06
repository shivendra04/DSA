import sys
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def bst_helper(i, max_bound, preorder):
    if i[0] == len(preorder) or preorder[i[0]]>max_bound:
        return None
    root = Node(preorder[i[0]])
    i[0] += 1
    root.left = bst_helper(i, root.val, preorder)
    root.right = bst_helper(i, max_bound, preorder)
    return root


def bst_from_preorder(preorder):
    i = [0]
    return bst_helper(i, sys.maxsize, preorder)


preorder = [4, 2, 1, 3, 6, 5, 7]
root = bst_from_preorder(preorder)

def preproder_traversal(root):
    if root is None:
        return None
    print(root.val, end = " ")
    preproder_traversal(root.left)
    preproder_traversal(root.right)

preproder_traversal(root)
