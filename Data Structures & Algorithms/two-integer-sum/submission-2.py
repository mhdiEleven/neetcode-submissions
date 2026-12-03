class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i1,r1 in enumerate(nums):
            for i2,r2 in enumerate(nums):
                if i1 == i2:
                    continue
                if r1+r2 == target:
                    return [i1,i2]
                
                
