class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        maxA = 0
        l, r = 0, len(heights)-1

        while l<r:
            if heights[l] > heights[r]:
                area = heights[r]*(r-l)
                r -= 1
            else:
                area = heights[l]*(r-l)
                l += 1
            
            maxA = max(maxA, area)
        
        return maxA