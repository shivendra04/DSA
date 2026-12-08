''''

There are n cities. Some of them are connected, while some are not. If city a is connected directly with city b, and city b is connected directly with city c, then city a is connected indirectly with city c.

A province is a group of directly or indirectly connected cities and no other cities outside of the group.

You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith city and the jth city are directly connected, and isConnected[i][j] = 0 otherwise.

Return the total number of provinces.

 

Example 1:


Input: isConnected = [[1,1,0],[1,1,0],[0,0,1]]
Output: 2
Example 2:


Input: isConnected = [[1,0,0],[0,1,0],[0,0,1]]
Output: 3

'''

def dfs(city, visited, isConnected):
    visited[city] = True
    for neigh in range(len(isConnected)):
        if isConnected[city][neigh] and not visited[neigh]:
            dfs(neigh, visited, isConnected)
        

def no_of_provinces(isConnected):
    no_of_cities = len(isConnected)
    visited = [False]*no_of_cities
    no_or_provinces = 0
    for city in range(no_of_cities):
        if not visited[city]:
            no_or_provinces += 1
            dfs(city, visited, isConnected)
    return no_or_provinces


def main():
    isConnected = [[1,0,0],[0,1,0],[0,0,1]]
    return no_of_provinces(isConnected)

print(main())