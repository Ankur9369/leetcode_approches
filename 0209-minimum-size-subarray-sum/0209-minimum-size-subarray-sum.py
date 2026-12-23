class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        high=0
        low=0
        tar_sum=0
        min_length=float('inf')
        while high<len(nums):
            tar_sum+=nums[high]
            while tar_sum >=target:
                len_res=high-low +1
                min_length=min(min_length,len_res)
                tar_sum -= nums[low]
                low+=1
            high+=1
        if min_length==float('inf'):
            return 0
        return min_length
