class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        consec = set()
        for num in nums:
            consec.add(num)
        longest = 0
        for num in consec:
            if num - 1 in consec:
                continue
            else:
                streak = 1
                while num + 1 in consec:
                    streak += 1
                    num += 1
                if streak > longest:
                        longest = streak
        return longest