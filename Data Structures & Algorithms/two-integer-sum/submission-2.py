class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       HashMap={}
       for index,number in enumerate(nums):
        diff=target-number
        if diff in HashMap:
            return [HashMap[diff],index]     
        HashMap[number]=index
       return       