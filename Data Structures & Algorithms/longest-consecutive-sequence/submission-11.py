class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        for i in nums:
            curlen = 0
            tmp = i
            if tmp-1 not in nums:
                while tmp+curlen in nums:
                    curlen+=1
            res=max(res, curlen)
        return res