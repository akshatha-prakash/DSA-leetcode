class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        result=[]
        for num in range(left,right+1):
            original=num
            valid=True
            while num>0:
                digit=num%10
                if digit==0:
                    valid=False
                    break
                if original % digit!=0:
                    valid = False
                    break
                num=num//10    
            if valid:
                result.append(original)
        return result                   

        