def insertion_sort(nums):
    # at the start, sorted is [0, 0] and unsorted is [1, n-1]
    # each iteration, we want to take the first element of unsorted list and insert 
    # at the correct place in the sorted list
    # scan through i in range [1, n-1] and sort n-1 elements (1st element already in place)
    n = len(nums)
    for i in range(1, n):
        # scan through the sorted list from j-1 to 0
        # if bigger or equal then the val is at its place
        # else it needs to be inserted before so shift the current nums[j] to the right
        # and compare to the prev element
        for j in range(i-1, -1, -1):
            if nums[j] >= nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
            else:
                break
        
    return nums 