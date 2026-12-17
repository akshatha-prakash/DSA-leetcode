class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        num1=set(nums1)
        result=set()

        for num in nums2:
            if num in num1:
                result.add(num)
                
        return list(result)

        