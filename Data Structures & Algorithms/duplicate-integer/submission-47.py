class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # return (len(nums) != len(set(nums)))

        res = set()
        for n in nums:
            if n in res:
                return True
            else:
                res.add(n)
        
        return False