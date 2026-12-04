from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def add_left_boundry(root, res):
    cur_node = root.left
    while cur_node:
        if  not is_leaf(cur_node):
            res.append(cur_node.val)
        if cur_node.left:
            cur_node = cur_node.left
        else:
            cur_node = cur_node.right


def add_leaf(root, res):
    if is_leaf(root):
        res.append(root.val)
        return
    if root.left:
        add_leaf(root.left, res)
    if root.right:
        add_leaf(root.right, res)

def add_right_boundry(root, res):
    cur_node = root.right
    temp = []
    while cur_node:
        if not is_leaf(cur_node):
            temp.append(cur_node.val)
        if cur_node.right:
            cur_node = cur_node.right
        else:
            cur_node = cur_node.left
    res.extend(temp[::-1])


def is_leaf(root):
    if root.left is None and root.right is None:
        return True

def boundry_traversal(root):
    res = []
    if root is None:
        return res
    if not is_leaf(root):
        res.append(root.val)
    add_left_boundry(root, res)
    add_leaf(root, res)
    add_right_boundry(root, res)
    return res
    


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(boundry_traversal(root))


