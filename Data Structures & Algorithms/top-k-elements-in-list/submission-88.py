class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        freq = [[] for i in range(len(nums) + 1)]

        for n in count:
            freq[count[n]].append(n)
        
        res = []
        for i in range(len(freq)-1, -1, -1):
            for num in freq[i]:
                if len(res) == k:
                    return res
                res.append(num)
        
        return res
            