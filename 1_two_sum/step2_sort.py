class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        if n <= 1:
            raise ValueError("input list needs more than 2 elements")
        num_and_index = [(num, i) for i, num in enumerate(nums)]
        num_and_index.sort()
        left = 0
        right = n - 1
        while left < right:
            total = num_and_index[left][0] + num_and_index[right][0]
            if total == target:
                return [num_and_index[left][1], num_and_index[right][1]]
            elif total < target:
                left += 1
            else:
                right -= 1
        raise ValueError("input list do not have appropriate pair")
