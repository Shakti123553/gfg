class Solution:
    def isSorted(self, arr):
        # code here
        less=arr[0]
        for i in range(1,len(arr)):
            if arr[i]>=less:
                less=arr[i]
            else:
                return False
        return True
                
            