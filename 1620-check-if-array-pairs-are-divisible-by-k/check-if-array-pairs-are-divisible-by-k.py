class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        freq = Counter(num % k for num in arr)

        for rem in freq:
            complement = (k - rem) % k

            if rem == complement:
                if freq[rem] % 2 != 0:
                    return False
            elif freq[rem] != freq[complement]:
                return False

        return True