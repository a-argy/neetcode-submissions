class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    #  # O(n^2) solution
    #     for i, val1 in enumerate(nums):
    #         for j, val2 in enumerate(nums):
    #             if i == j:
    #                 continue
    #             if val1 + val2 == target:
    #                 return list([i, j])

        #O(n) solution
        store = defaultdict(int)
        for i, val in enumerate(nums):
            if store[target - val] != 0:
                return list([(store[target - val] - 1), i])
            store[val] = i + 1




        