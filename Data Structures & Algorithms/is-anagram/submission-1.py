class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t_seen = {}
        s_seen = {}
        if len(s) != len(t):
            return False
        for tchar in t:
            t_seen[tchar] = t_seen.get(tchar, 0) + 1
        for schar in s:
            s_seen[schar] = s_seen.get(schar, 0) + 1
        if t_seen != s_seen:
            return False
        return True

        
        