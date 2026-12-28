class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        if len(nums) <= 1:
            raise ValueError("input list needs more than 2 elements")
        num_to_index = {}
        for i, num in enumerate(nums):
            residual = target - num
            if residual in num_to_index:
                return [num_to_index[residual], i]
            num_to_index[num] = i
        raise ValueError("input list do not have appropriate pair")
