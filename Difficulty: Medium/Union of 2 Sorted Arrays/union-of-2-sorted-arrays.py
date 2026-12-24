class Solution:
    def findUnion(self, a: list[int], b: list[int]) -> list[int]:
        # code here
        result=[]
        i,j=0,0
        while(i<len(a) and j<len(b)):
            if a[i]<=b[j]:
                result.append(a[i])
                i+=1
            else:
                result.append(b[j])
                j+=1
        if i<len(a):
            while i<len(a):
                result.append(a[i])
                i+=1
        if j<len(b):
            while j<len(b):
                result.append(b[j])
                j+=1
        result=list(sorted(set(result)))
        return result
        
            
            