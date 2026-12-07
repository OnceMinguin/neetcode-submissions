class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        s1_sorted_text = sorted(s1)

        for i in range(len(s2) - k + 1):
            substring = s2[i:i+k]

            if sorted(substring) == s1_sorted_text:
                return True

        return False