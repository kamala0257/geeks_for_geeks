class Solution:
    def countSubarrays(self, arr, l, r):
        def count(k):
            ans = 0
            length = 0

            for x in arr:
                if x <= k:
                    length += 1
                    ans += length
                else:
                    length = 0

            return ans

        return count(r) - count(l - 1)
