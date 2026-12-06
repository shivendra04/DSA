class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def kth_lastest_element(root, k, counter):
    if root is None:
        return
    result = kth_lastest_element(root.right, k, counter)
    if result is not None:
        return result
    counter[0] += 1
    if counter[0] == k:
        return root.val
    return kth_lastest_element(root.left, k, counter)
    
    

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

k = 4
counter = [0]
print(kth_lastest_element(root, k, counter))