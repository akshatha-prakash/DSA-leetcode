class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result=0
        for num in nums:
            result=result^num
        return result

# EXAMPLE
# a ^ a = 0
# a ^ 0 = a

# nums=[4,1,2,1,2]
# 4^1^2^1^2
# 4^(1^1)^(2^2)
# 4^0^0
# ans=4 

        