class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        low=0
        high=k-1
        sum_before=0
        max_avg=float('-inf')
        for i in range(k):
            sum_before+=nums[i]
        max_avg=max(sum_before,max_avg)
        while high <len(nums)-1:
            
            high+=1
            low+=1
            sum_before= sum_before-nums[low-1]+ nums[high]
            max_avg=max(max_avg,sum_before)
        

        return float(max_avg)/k

        
        