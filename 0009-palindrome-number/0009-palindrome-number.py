class Solution:
    def isPalindrome(self, x: int) -> bool:
        # x = str(x)
        # if x == x[::-1]:
        #     return True
        # else:
        #     return False    
        if x<0:
            return False
        original = x
        reverse = 0
        while x>0:
            digit = x%10
            reverse = reverse*10+digit
            x=x//10
        return original == reverse        
        