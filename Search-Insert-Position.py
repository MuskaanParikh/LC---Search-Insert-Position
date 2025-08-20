class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if nums.count(target) > 1: 
            return nums.index(target)

        nums.append(target)
        
        return sorted(nums).index(target)
        