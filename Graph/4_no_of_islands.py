'''
200. Number of Islands
Medium
Topics
premium lock icon
Companies
Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically or diagonally. You may assume all four edges of the grid are all surrounded by water.

 

Example 1:

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: ?
Example 2:

Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: ?

'''

from collections import deque

def bsf(start_i, start_j, rows, cols, visited, grid):
    directions = [
        (-1,-1) , (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1), (1, 0),   (1, 1),
    ]
    dq = deque([(start_i, start_j)])
    visited[start_i][start_j] = True
    while dq:
        i, j = dq.popleft()
        for di, dj in directions:
            ni = di + i
            nj = dj + j
            if (ni>=0 and ni<rows) and (nj>=0 and nj<cols) and not visited[ni][nj] and grid[ni][nj] == "1":
                visited[ni][nj] = True
                dq.append((ni, nj))


def number_of_island(grid):
    rows = len(grid)
    cols = len(grid[0])
    visited = [[False for _ in range(cols)]for _ in range(rows)]
    island_count = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == "1" and not visited[i][j]:
                bsf(i, j,rows, cols, visited, grid)
                island_count += 1
    return island_count


def main():

    grid = [
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]
    return number_of_island(grid)

print(main())
    