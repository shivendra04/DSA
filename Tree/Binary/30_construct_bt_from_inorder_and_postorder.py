class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_tree(postorder, inorder_map, post_index, in_start, in_end):
    if in_start>in_end:
        return None

    root_val = postorder[post_index[0]]
    root = Node(root_val)

    post_index[0] -= 1

    inorder_mid = inorder_map[root_val]

    root.right = build_tree(postorder, inorder_map, post_index, inorder_mid+1, in_end)
    root.left = build_tree(postorder, inorder_map, post_index, in_start, inorder_mid-1)
    return root

def construct_tree(inorder, postorder):
    inorder_map = {}
    for i in range(len(inorder)):
        inorder_map[inorder[i]] = i

    post_index = [len(postorder) - 1]

    return build_tree(postorder, inorder_map, post_index, 0, len(inorder)-1)


inorder = [4, 2, 5, 1, 6, 3, 7]
postorder = [4, 5, 2, 6, 7, 3, 1]

root = construct_tree(inorder, postorder)

def inorder_traversal(root):
    if root is None:
        return
    inorder_traversal(root.left)
    print(root.val, end='')
    inorder_traversal(root.right)


inorder_traversal(root)