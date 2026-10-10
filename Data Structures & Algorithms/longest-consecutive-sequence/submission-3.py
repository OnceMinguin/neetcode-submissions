class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()
        max_consecutive = 1
        curr_consecutive = 1
        for i in range(len(nums) - 1):
            if nums[i+1] == nums[i]:
                continue
            if nums[i+1]-nums[i] == 1:
                curr_consecutive += 1
            else:
                if curr_consecutive > max_consecutive:
                    max_consecutive = curr_consecutive
                curr_consecutive = 1
        return max(max_consecutive, curr_consecutive)
