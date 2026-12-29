
from collections import Counter

class Solution:
    def minSubsets(self, arr):
        freq = Counter(arr)
        return max(freq.values())
