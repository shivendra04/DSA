class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_tree(preorder, inorder_map, pre_start, in_start, in_end):
    if in_start>in_end:
        return None

    root_val = preorder[pre_start]
    root = Node(root_val)

    inorder_mid = inorder_map[root_val]
    left_size = inorder_mid-in_start

    root.left = build_tree(preorder, inorder_map, pre_start+1, in_start, inorder_mid-1)
    root.right = build_tree(preorder, inorder_map, pre_start+left_size+1, inorder_mid+1, in_end)
    return root

def construct_tree(inorder, preorder):
    inorder_map = {}
    for i in range(len(inorder)):
        inorder_map[inorder[i]] = i

    return build_tree(preorder, inorder_map, 0, 0, len(inorder)-1)


preorder = [1, 2, 4, 5, 3, 6, 7]
inorder = [4, 2, 5, 1, 6, 3, 7]

root = construct_tree(inorder, preorder)

def inorder_traversal(root):
    if root is None:
        return
    inorder_traversal(root.left)
    print(root.val, end='')
    inorder_traversal(root.right)


inorder_traversal(root)