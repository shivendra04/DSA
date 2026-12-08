'''
Given an undirected graph with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[u] contains all vertices adjacent to vertex u, find if the graph contains a cycle.

Note: The graph may consist of multiple connected components.

Examples:



Input: adj[][]= [[1, 2], [0, 2], [0, 1, 3], [2]]

file
 
Output: true
Explanation: There is a cycle 0 -> 2 -> 1  -> 0

Input: adj[][] = [[1], [0, 2], [1, 3], [2]] 

file
 
Output: false
Explanation: There is no cycle in the given graph.

'''
from collections import deque
def detect_cycle(adj):
    v = len(adj)
    visited = [False]*v
    for start in range(len(adj)):
        if visited[start]:
            continue
        
        dq = deque([(start, -1)])
        visited[start] = True
        
        while dq:
            node, parent = dq.popleft()
            for neign in adj[node]:
                if not visited[neign]:
                    visited[neign] = True
                    dq.append((neign, node))
                elif parent != neign:
                    return True
    return False
            
def main():
   adj= [[1, 2], [0, 2], [0, 1, 3], [2]]
   return detect_cycle(adj)

print(main())