class Solution:
    from collections import Counter
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #fixed window
        w = len(s1)
        s1_counts = Counter(s1)
        window_counter = Counter(s2[:w])
        if window_counter == s1_counts:
            return True

        print(s1_counts, window_counter)

        for i in range(len(s2) - w):
            window_counter[s2[i + w]] = window_counter.get(s2[i+w], 0) + 1
            window_counter[s2[i]] -= 1
            print(s1_counts, window_counter)
            if window_counter == s1_counts:
                return True

        return False