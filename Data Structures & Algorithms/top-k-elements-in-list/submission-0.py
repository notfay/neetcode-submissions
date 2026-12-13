from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        output = []

        sorted_count = sorted(count.items(), key=lambda item: item[1], reverse=True)

        for c in range(k):
            output.append(sorted_count[c][0])   # [0] = the number, not [1]

        return output