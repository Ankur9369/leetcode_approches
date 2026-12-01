class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        store =set(nums)
        max_count=0
        
        for num in store:
            
            if num-1 not in store:
                
                count=1
                current=num
            
                while current+1 in store:
                    current+=1
                    count+=1
                max_count=max(count,max_count)
        return max_count
