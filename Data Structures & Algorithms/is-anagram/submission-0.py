class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1, map2 = dict(), dict()
        for c in s:
            map1[c] = 1 + map1.get(c, 0)
        for c in t:
            map2[c] = 1 + map2.get(c, 0)
        
        return map1 == map2