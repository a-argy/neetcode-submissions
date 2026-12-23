# class Solution:
#     def threeSum(self, nums: List[int]) -> List[List[int]]:
#         nums.sort()

#         intermediate = set()

#         for i, num in enumerate(nums):
#             candidates = self.twosum(nums, -num, i)
#             for candidate in candidates:
#                 second, third = candidate
#                 if (second, third) == (-1, -1):
#                     continue
#                 else:
#                     candidate = [nums[i], nums[second], nums[third]]
#                     candidate.sort()
#                     candidate = tuple(candidate)
#                     intermediate.add(candidate)
#         result = []
#         for elems in intermediate:
#             result.append(list(elems))



#         return result


#     def twosum(self, nums: List[int], target, exclude) -> List[tuple]:
#         result = []
#         left, right = 0, len(nums) - 1

#         while left < right:
#             if (nums[left] + nums[right]) < target or left == exclude: 
#                 left += 1
#             elif (nums[left] + nums[right]) > target or right == exclude:
#                 right -= 1
#             elif (nums[left] + nums[right]) == target:
#                 result.append((left, right))
#                 left += 1
#                 right -= 1

#         if len(result) == 0:
#             return[(-1, -1)]
#         else:
#             return result


# class Solution:
#     def threeSum(self, nums: List[int]) -> List[List[int]]:
#         nums.sort()

#         result = []
#         last = float('-inf')

#         for i, num in enumerate(nums):
#             if num == last:
#                 continue
#             second, third = self.twosum(nums, -num, i)
#             if (second, third) == (-1, -1):
#                 continue
#             else:
#                 result.append([nums[i], nums[second], nums[third]])
#             last = num
#         return result


#     def twosum(self, nums: List[int], target, exclude) -> tuple:
#         left, right = 0, len(nums) - 1

#         while left < right:
#             if (nums[left] + nums[right]) < target or left == exclude: 
#                 left += 1
#             elif (nums[left] + nums[right]) > target or right == exclude:
#                 right -= 1
#             elif (nums[left] + nums[right]) == target:
#                 return (left, right)


#         return (-1, -1)

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = num + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([num, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return result


        

        