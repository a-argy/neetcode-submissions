class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # left = 0
        # right = len(nums) - 1
        # while left <= right:
        #     mid = left + (right - left) // 2
        #     if target < nums[mid]:
        #         right = mid - 1
        #     elif target > nums[mid]:
        #         left = mid + 1
        #     else:
        #         return mid
        # return -1

# search for the shift first
        left = 0
        right = len(nums) - 1
        length = len(nums)
        mid = 0
        while left < right:
            
            mid = left + (right - left) // 2
            if nums[mid] < nums[right]:
                right = mid
            elif nums[mid] > nums[right]:
                left = mid + 1



        shift = left 


        left = 0 + shift
        right = len(nums) + shift - 1
        while left <= right:
            mid = left + (right - left) // 2
            if target < nums[mid % length]:
                right = mid - 1
            elif target > nums[mid % length]:
                left = mid + 1
            else:
                return mid % length
        return -1


        