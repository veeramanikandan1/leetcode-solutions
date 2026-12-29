class Solution:
    def isPalindrome(self, s: str) -> bool:
        s="".join(s)
        a=""
        for ch in s:
            if ch.isalnum():
                a+=ch

        a=a.lower()
    
        left=0
        right=len(a)-1
        f=0
        if len(a)<=1:
            f=1
        while left < right:
            if a[left]!=a[right]:
                f=0
                break
            else:
                left+=1
                right-=1
                f=1
                continue
            
        if f==1:
            return True 
        else:
            return False

