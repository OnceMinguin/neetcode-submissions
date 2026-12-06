class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = set()

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            if i > 0 and nums[i] == nums[i - 1]:
                    continue
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total > 0:
                    right -= 1

                elif total < 0:
                    left += 1

                else:
                    triplet = tuple(sorted([nums[i], nums[left], nums[right]]))
                    result.add(triplet)
                    left += 1
                    right -= 1


        return [list(t) for t in result]