class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n=numbers
        left=0
        right=len(n)-1
        while left<right:
            a=n[left]+n[right]
            if a==target:
                return left+1,right+1
            elif a<target:
                left+=1
            else:
                right-=1