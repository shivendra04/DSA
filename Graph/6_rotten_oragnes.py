'''
You are given an m x n grid where each cell can have one of three values:

0 representing an empty cell,
1 representing a fresh orange, or
2 representing a rotten orange.
Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.

 

Example 1:


Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4
Example 2:

Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1
Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens 4-directionally.
Example 3:

Input: grid = [[0,2]]
Output: 0
Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.
 

Constraints:

m == grid.length
n == grid[i].length
1 <= m, n <= 10
grid[i][j] is 0, 1, or 2.
'''
from collections import deque

def rotten_oragnes(grid):
    rows = len(grid)
    cols = len(grid[0])
    directions = [
                (-1, 0),
        (0, -1),        (0, 1),
                (1, 0)
    ]
    dq = deque()
    visited = [[False for _ in range(cols)]for _ in range(rows)]
    fresh = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 2:
                dq.append((row, col, 0))
            elif grid[row][col] == 1:
                fresh += 1

    minutes = 0
    while dq:
        i, j, time = dq.popleft()
        minutes = time
        for di, dj in directions:
            ni = di+i
            nj = dj+j
            if(ni>=0 and ni<rows) and (nj>=0 and nj<cols) and grid[ni][nj] == 1:
                grid[ni][nj] = 2
                fresh -= 1
                dq.append((ni, nj, time+1))
    return minutes if fresh == 0 else -1


def main():
    grid = [[2,1,1],[1,1,0],[0,1,1]]
    print(rotten_oragnes(grid))

main()