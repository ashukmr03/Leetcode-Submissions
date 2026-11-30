class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        def ok(d):
            c, last = 1, position[0]
            for p in position[1:]:
                if p - last >= d:
                    c += 1
                    last = p
            return c >= m
        lo, hi, ans = 1, position[-1] - position[0], 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans