from collections import deque
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def max_width_of_bt(root):
    if root is None:
        return 0
    dq = deque([(root, 0)])
    ans = 0
    while dq:
        size = len(dq)
        nmin = dq[0][1]
        first = last = 0
        for i in range(size):
            node, id = dq.popleft()
            cur_id = id-nmin
            if i == 0:
                first = cur_id
            if i == size-1:
                last = cur_id
            if node.left:
                dq.append((node.left, cur_id*2+1))
            if node.right:
                dq.append((node.right, cur_id*2+2))
        ans = max(ans, last - first + 1)
    return ans



root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
node1 = root.right
node2 = root.left.left
print(max_width_of_bt(root))
