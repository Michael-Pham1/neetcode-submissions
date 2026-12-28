class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        end = len(numbers) - 1
        for i in range(len(numbers)):
            other = target - numbers[i]
            for j in range(end, i, -1):
                if numbers[j] > other:
                    end -= 1
                elif numbers[j] == other:
                    return [i + 1, j + 1]
                else:
                    break
        return []