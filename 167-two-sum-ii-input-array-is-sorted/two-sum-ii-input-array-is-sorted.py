class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left=0
        right=len(numbers)-1
        for i in range(len(numbers)):
            a=numbers[left]+numbers[right]
            if a==target:
                return left+1,right+1 
            elif a>target:
                right-=1
            else:
                left+=1