class Solution:
    def toHex(self, num: int) -> str:
        if num==0:
            return "0"
        hex_chars="0123456789abcdef"
        num = num & 0xffffffff 
        result=""
        while num:
            remainder=num%16
            result=hex_chars[remainder]+result
            num//=16
        return result    
               