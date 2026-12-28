'''
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

 

Example 1:

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.
Example 2:

Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.
Example 3:

Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.
'''

# a + b + c = 0 ==> b + c = 0 - a
def three_sum(arr):
    arr.sort()
    ans = []
    n = len(arr)
    i = 0
    while i < n - 2:
        if i == 0 or (i>0 and arr[i] != arr[i-1]):
            low = i + 1
            high = n - 1
            sum = 0 - arr[i]
            while low < high:
                if arr[low] + arr[high] == sum:
                    ans.append((arr[i], arr[low], arr[high]))
                    while low < high and arr[low] == arr[low + 1]:
                        low += 1
                    while low < high and arr[high] == arr[high-1]:
                        high -= 1
                    low += 1
                    high -= 1
                elif arr[low] + arr[high] < sum:
                    low += 1
                else:
                    high -= 1
        i += 1
    return ans

nums = [-1,0,1,2,-1,-4]
print(three_sum(nums))


nums = [0,1,1]
print(three_sum(nums))

