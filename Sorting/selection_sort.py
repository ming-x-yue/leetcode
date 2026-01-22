# O(n^2) worse and average
def selection_sort(nums:list[int]):
    # sorted is [0, -1] and unsorted is [0, n-1] -> [0, i-1] and [i, n-1]
    # each time scanning through [i, n-1] to find min and insert at the beginning at index i
    # so next iteration, i=i+1 and the old index i becomes sorted 
    n=len(nums)
    # outer loop: insert smallest at index i from 0 to n-2
    for i in range(n-1):
        # 0, 1, 2, 3
        min_idx = i
        min_val = nums[i]
        for j in range(i, n):
            # inner loop: scanning range [i, n-1] to find min 
            if min_val > nums[j]:
                min_val = nums[j]
                min_idx = j
        nums[i], nums[min_idx] = nums[min_idx], nums[i]
    
    return nums