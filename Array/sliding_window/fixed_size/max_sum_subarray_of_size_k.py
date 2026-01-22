"""
Given an array of integers arr[]  and a number k. Return the maximum sum of a subarray of size k.

Note: A subarray is a contiguous part of any given array.

Validation:
- can contain duplicate values 
- integer both positive and negative
- empty is 0
- k is an int positive, assume k > 0 
- assume k <= n

Example 1: (only positive)
input: nums = [4, 3, 2, 1], k = 3
output: 9

Example 2: (both positive and negative)
input: nums = [3, -2, 4, 5], k = 2
output: 9
"""
"""
1. Two pointers to denote the window 
2. a variable to store current value and current optimization
3. a single loop that iterates over each element once and expands the window by one (move right pointer)
and shrinks the window by 1 when condition is satisfied (because keep adding will unsatisfy the condition) and record result
4. handle edge and corner cases 
"""
def maxSumSubarraySum(nums: list[int], k: int):
    left = 0
    right = 0 # points to next element to be added 
    max_sum = float('-inf') # result to be returned, -inf because might contain negatives
    curr_sum = 0 # result of current window 
    n = len(nums) # condition
    
    # if k can be 0 and nums can be empty, need additional conditions 
    if k == 0 or n == 0:
        return 0
    
    while right < n:
        # keep growing the window by adding all possible next elements to the right one by one
        curr_sum += nums[right]
        right += 1
        if right - left + 1 >= k: # left < right? when? probably when left might get past right
            max_sum = max(max_sum, curr_sum)
            curr_sum -= nums[left]
            left += 1
    return max_sum

def maxSumSubarraySum2(nums: list[int], k: int):
    max_sum = float('-inf')
    curr_sum = 0
    n = len(nums)

    for right in range(n):
        # keeps adding new element to the window 
        curr_sum += nums[right]
        # when window size is higher than k, for each new element added, we need to update and shrink
        if right >= k - 1:
            max_sum = max(max_sum, curr_sum)
            curr_sum -= nums[right - (k - 1)] # remove first element, last index - # steps (# elements - 1)
    
    return max_sum


if __name__ == "__main__":
    inputs_list = [
        ([1, 2, 3, 4], 3),
        ([3, -2, 4, 5], 2),
        ([], 2)
    ]
    for inputs in inputs_list:
        print(f"max sum for nums: {inputs[0]} and k: {inputs[1]} is {maxSumSubarraySum2(*inputs)}")
    

            