class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen_set = {}

        for i, x in enumerate (nums):
            seen = target - x
            if seen in seen_set:
                return (seen_set[seen],i)
                break
            seen_set[x] = i