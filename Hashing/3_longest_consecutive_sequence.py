'''
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.

 

Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
Example 2:

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
Example 3:

Input: nums = [1,0,1,2]
Output: 3
 

Constraints:

0 <= nums.length <= 105
-109 <= nums[i] <= 109
'''



def count_consecutive_sequence(seq):
    hash_set = set(seq)
    longest_streak = 0
    for num in hash_set:
        if num-1 not in hash_set:
            cur_num = num
            cur_streak = 1
            while cur_num+1 in hash_set:
                cur_num += 1
                cur_streak += 1
            longest_streak = max(longest_streak, cur_streak)
    return longest_streak


nums = [1,0,1,2]
print(count_consecutive_sequence(nums))

nums = [0,3,7,2,5,8,4,6,0,1]
print(count_consecutive_sequence(nums))

