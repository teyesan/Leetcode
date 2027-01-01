class Solution:
    def chalkReplacer(self, chalk: list[int], k: int) -> int:
        prefix = []
        total = 0

        for num in chalk:
            total += num
            prefix.append(total)

        k %= prefix[-1]

        return bisect_right(prefix, k)
