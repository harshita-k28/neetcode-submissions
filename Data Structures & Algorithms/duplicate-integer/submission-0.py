class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        PrevMap={}
        for i,n in enumerate(nums):
            if n in PrevMap:
                return True
            PrevMap[n]=i
        return False
