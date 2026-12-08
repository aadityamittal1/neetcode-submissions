class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = {}
        final = []
        for strr in strs:
            arr = [0]*26
            for char in strr:
                arr[ord(char.upper()) - 65] += 1
            arr = tuple(arr)
            results.setdefault(arr, []).append(strr)
        for value in results.values():
            final.append(value)
        return final