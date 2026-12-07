class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        length=len(s1)
        mp=[0]*26

        for ch in s1:
            mp[ord(ch) - ord("a")] -= 1
        diff = sum(1 for x in mp if x != 0)

        def update(idx: int, delta: int) -> None:
            nonlocal diff
            if mp[idx] == 0:      # 离开 0 -> 非0：差异种数 +1
                diff += 1
            mp[idx] += delta
            if mp[idx] == 0:      # 非0 -> 回到 0：差异种数 -1
                diff -= 1
        for r in range(len(s2)):
            update(ord(s2[r]) - ord("a"), +1)
            if r - length >= 0:
                update(ord(s2[r - length]) - ord("a"), -1)
            if diff == 0:
                return True
        return False
