class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def max_path_sum(root, max_sum):
    if root is None:
        return 0
    lmax = max(0, max_path_sum(root.left, max_sum))
    rmax = max(0, max_path_sum(root.right, max_sum))
    max_sum[0] = max(max_sum[0], lmax+rmax+root.val)
    return root.val + max(lmax, rmax)


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

max_sum = [float("-inf")]
max_path_sum(root, max_sum)
print(max_sum[0])