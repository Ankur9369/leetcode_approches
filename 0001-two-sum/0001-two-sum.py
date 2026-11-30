class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """ 
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         sum=nums[i]+nums[i]
        #         if sum==target:
        #             return [i,j]
        alredy_seen={}
        for i, num in enumerate(nums):
            diff=target-nums[i]
            if diff in alredy_seen:
                return [alredy_seen[diff],i]
            alredy_seen[num]=i
        return -1
        