from collections import defaultdict 
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        seen = defaultdict(int)
        for val in bulbs:
            seen[val] += 1
        
        res = []
        for bulb, val in seen.items():
            if val & 1:
                res.append(bulb)
        return res
