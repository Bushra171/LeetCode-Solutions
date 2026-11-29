class Solution:
    def numberOfSteps(self, num: int) -> int:
        
        #Base Case
        if num==0:
            return 0
        #Recursive Case
        if num%2==0:
            num=num//2
        else:
            num=num-1
        return 1+self.numberOfSteps(num)
