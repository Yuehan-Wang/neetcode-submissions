class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list, t_list = [0] * 26, [0] * 26
        for si in s:
            s_list[ord(si) - ord('a')] += 1
        for ti in t:
            t_list[ord(ti) - ord('a')] += 1
        print(s_list, t_list)
        return s_list == t_list