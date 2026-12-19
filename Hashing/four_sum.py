'''

Given an array nums of n integers, return an array of all the unique quadruplets [nums[a], nums[b], nums[c], nums[d]] such that:

0 <= a, b, c, d < n
a, b, c, and d are distinct.
nums[a] + nums[b] + nums[c] + nums[d] == target
You may return the answer in any order.

 

Example 1:

Input: nums = [1,0,-1,0,-2,2], target = 0
Output: [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
Example 2:

Input: nums = [2,2,2,2,2], target = 8
Output: [[2,2,2,2]]
 

Constraints:

1 <= nums.length <= 200
-109 <= nums[i] <= 109
-109 <= target <= 109
'''


def four_sum(arr, target):
    arr.sort()
    ans = []
    size = len(arr)
    i = 0
    while i < size-1:
        j = i + 1
        while j < size-1 :
            remaining_sum = target-arr[i]-arr[j]
            front = j+1
            back = size-1
            while front<back:
                two_sum =  arr[front] + arr[back]
                if two_sum < remaining_sum:
                    front += 1
                elif two_sum>remaining_sum:
                    back -= 1
                else:
                    quad = (arr[i], arr[j], arr[front], arr[back])
                    ans.append(quad)
                    
                    while front < back and  arr[front] == quad[2]:
                        front += 1
                    while front<back and arr[back] == quad[3]:
                        back -= 1

            while j<size-1 and arr[j+1] == arr[j]:
                j += 1
            j += 1
        while i<size-1 and arr[i+1] == arr[i]:
            i += 1
        i += 1

    return ans 

nums = [2,2,2,2,2] 
target = 8

print(four_sum(nums, target))


nums = [1,0,-1,0,-2,2]
target = 0

print(four_sum(nums, target))