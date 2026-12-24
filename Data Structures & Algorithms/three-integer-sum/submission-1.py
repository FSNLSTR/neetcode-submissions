class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:


        nums.sort()
        result = []

        for i in range(0, len(nums)):
            fixedNum = nums[i]
            left, right = i+1, len(nums)-1

            # skip repeat fixed values, no new combinations will be foiund
            if i > 0 and nums[i] == nums[i-1]:
                continue

            while left < right:

                # add unique complements to result array if target is hit, otherwise move inward
                complement = nums[left] + nums[right]
                if complement + fixedNum == 0:
                    left_value = nums[left]
                    right_value = nums[right]
                    result.append([fixedNum, left_value, right_value])

                    left+=1
                    right-=1

                    # Handle duplicates
                    while left < right and nums[left] == left_value:
                        left += 1
                    while left < right and nums[right] == right_value:
                        right -= 1

                elif complement + fixedNum > 0:
                    right-=1
                else:
                    left+=1
        return result

