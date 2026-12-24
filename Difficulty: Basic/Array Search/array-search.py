class Solution:
    def search(self, arr: list[int], x: int) -> int:
        # code here
        for i in range(0,len(arr)):
            if x==arr[i]:
                return i
        return -1