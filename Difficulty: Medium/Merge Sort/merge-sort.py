
class Solution:
    def mergeSort(self, arr, l, r):
        if l >= r:
            return

        mid = (l + r) // 2

        self.mergeSort(arr, l, mid)
        self.mergeSort(arr, mid + 1, r)

        self.merge_arr(arr, l, mid, r)

    def merge_arr(self, arr, l, mid, r):
        left = arr[l:mid + 1]
        right = arr[mid + 1:r + 1]

        result = []
        i, j = 0, 0

        n, m = len(left), len(right)

        while i < n and j < m:
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        while i < n:
            result.append(left[i])
            i += 1

        while j < m:
            result.append(right[j])
            j += 1

        arr[l:r + 1] = result
