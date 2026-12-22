'''
Given a string s, find the length of the longest substring without duplicate characters.

 

Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
'''

def longest_substring_without_repeat(substr):
    size = len(substr)
    left = 0
    right = 0
    length = 0
    char_map = {}
    while right < size:
        char = substr[right]
        if char in char_map:
            left = max(char_map[substr[right]] + 1, left)
        char_map[substr[right]] = right
        length = max(length, right - left + 1)
        right += 1

    return length

s = "pwwkew"
print(longest_substring_without_repeat(s))

s = "bbbbb"
print(longest_substring_without_repeat(s))