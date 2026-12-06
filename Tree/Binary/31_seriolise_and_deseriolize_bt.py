from collections import deque
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def serialize(root):
    if root is None:
        return ""
    dq = deque([root])
    ser_string = ""
    while dq:
        node = dq.popleft()

        if node is None:
            ser_string += '#,'
        else:
            ser_string += str(node.val) + ','
            dq.append(node.left)
            dq.append(node.right)

    return ser_string


def deseriolize(ser_str):
    if ser_str == "":
        return None
    tokens = ser_str.split(",")
    root = Node(int(tokens[0]))
    dq = deque([root])
    index = 1
    
    while dq and index < len(tokens):
        node = dq.popleft()
        index_val = tokens[index]
        
        if index_val == '#':
            node.left = None
        else:
            node.left = Node(int(index_val))
            dq.append(node.left)

        index += 1
        if index < len(tokens):
            index_val = tokens[index]

            if index_val == '#':
                node.right = None
            else:
                node.right = Node(int(index_val))
                dq.append(node.right)
        index += 1
    return root

    
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

ser_string = serialize(root)
print("ser string:", ser_string)
root = deseriolize(ser_string)
print(root.val)
print(root.left.val)
print(root.right.val)
print(root.left.left.val)
print(root.left.right .val)
