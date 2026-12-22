class Solution:
    def isPalindrome(self, s):
        # code here
        l=0
        r=len(s)-1
        def func(s,l,r):
            if s[l] == s[r]:
                l+=1
                r-=1
                if l>=r:
                    return True
                else:
                    return func(s,l,r)
            else:
                return False
        return func(s,l,r)
        
                
            
