class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def find_dia_of_tree(root, dia):
    if root is None:
        return 0
    lh = find_dia_of_tree(root.left, dia)
    rh = find_dia_of_tree(root.right, dia)
    dia[0] = max(dia[0], lh+rh)
    return 1 + max(lh, rh)


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

dia = [0]
find_dia_of_tree(root, dia)
print(dia[0])