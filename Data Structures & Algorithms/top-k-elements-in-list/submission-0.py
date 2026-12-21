import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        for num, frequency in freq.items():
            heapq.heappush(res, (-frequency, num))
        return [heapq.heappop(res)[1] for i in range(k)]
        