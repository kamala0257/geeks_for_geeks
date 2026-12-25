
class Solution:
    def findNthTerm(self, n, arr):
        MOD = 10**9 + 7
        k = len(arr)

        a = [x % MOD for x in arr]

        if n < k:
            return a[n]

        product = 1
        for x in a:
            product = (product * x) % MOD

        for i in range(k, n + 1):
            a.append(product)

            product = (product * product) % MOD
            product = (product * pow(a[i-k], MOD-2, MOD)) % MOD

        return a[n]
