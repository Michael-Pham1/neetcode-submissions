class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        res = 0
        #figuring out the acutal value
        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            if area > res:
                res = area
            #condition for moving the two pointers
            if heights[l] <= heights[r]:
                l += 1
            else: 
                r -= 1
            
        return res
