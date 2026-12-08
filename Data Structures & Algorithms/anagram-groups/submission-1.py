class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = {}
        final = []
        for strr in strs:
            arr = [0]*26
            for char in strr:
                arr[ord(char) - ord('a')] += 1
            arr = tuple(arr)
            results.setdefault(arr, []).append(strr)
        return list(results.values())