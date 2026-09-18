class Solution:
        nums = List[int]
        target = List[int]
        for i in range(nums):
            for j in range(1,nums):
                if nums[i]+nums[j]==target:
                    return[i,j]