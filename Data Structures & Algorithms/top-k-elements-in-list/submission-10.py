class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums)+1)]
        freq = {}
        for i in nums:
            freq[i] = 1 + freq.get(i, 0)
        for i, v in freq.items():
            buckets[v].append(i)
        
        res = []
        for i in range(len(nums), -1, -1):
            for v in buckets[i]:
                res.append(v)
            if len(res)==k:
                return res