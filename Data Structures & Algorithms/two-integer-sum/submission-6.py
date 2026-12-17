class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for idx, i in enumerate(nums):
            rem = target - i
            new_nums = nums[:idx] + nums[idx+1:]
            if rem in new_nums:
                if rem != i:
                    return [idx, nums.index(rem)]
                else:
                    first = idx
                    second = nums.index(i, first + 1)
                    return [first, second]