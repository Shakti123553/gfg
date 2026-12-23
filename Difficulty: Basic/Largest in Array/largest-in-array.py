class Solution:
    def largest(self, arr):
        # code here
        high=arr[0]
        for i in range(1,len(arr)):
            high=max(high,arr[i])
        return high
