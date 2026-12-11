class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets = defaultdict(list)

        for s in strs:
            myHash = [0]*26
            for c in s:
                myHash[ord(c)- ord("a")] += 1
            hashed = tuple(myHash)
            buckets[hashed].append(s)
        return list(buckets.values())