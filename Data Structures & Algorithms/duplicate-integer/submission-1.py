class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        PrevMap = {}
        for i,x in enumerate(nums):
            if x in PrevMap:
                return True
            PrevMap[x] = i
        return False

