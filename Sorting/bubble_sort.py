from randomArrayGen.random_array_gen import gen_rand_arr
import copy

# O(n^2) all case 
def bubble_sort(nums:list[int]):
    # bubble up the largest element to the end each iteration by swapping the largest
    # [3, 2, 1, 0]
    n = len(nums)
    # outer loop: place the next largest element from unsorted array at index j
    # stop at index 1 because index 0 is the only remaining element and it is automatically sorted 
    for j in range(n-1, 0, -1):  
        for i in range(j):
            # continuously swap adjacent elements that are out of order to place the largest on the right
            if nums[i] > nums[i+1]:
                nums[i], nums[i+1] = nums[i+1], nums[i]
    
    return nums 

# O(n^2) worse and average, O(n) best if array already sorted
def bubble_sort_opt(nums:list[int]):
    # bubble up the largest element to the end each iteration by swapping the largest
    # [3, 2, 1, 0]
    n = len(nums)
    flag = True # if having done any swaps in last outer loop, if False end here
    # outer loop: place the next largest element from unsorted array at index j
    # stop at index 1 because index 0 is the only remaining element and it is automatically sorted 
    for j in range(n-1, 0, -1):  
        if not flag:
            break
        flag = False # before starting inner loop swapping, set to False
        for i in range(j):
            # continuously swap adjacent elements that are out of order to place the largest on the right
            if nums[i] > nums[i+1]:
                nums[i], nums[i+1] = nums[i+1], nums[i]
                flag = True # if swap at least once
    
    return nums 


