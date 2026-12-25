class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Hashmap = {} # key = nums values until required pair is found and value = index
        for i,x in enumerate(nums):
            diff = target - x
            if diff in Hashmap:
                return [Hashmap[diff], i]
            Hashmap[x] = i
        return []     