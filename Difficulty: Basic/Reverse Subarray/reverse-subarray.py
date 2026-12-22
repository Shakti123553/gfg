class Solution:
	def reverseSubArray(self,arr,l,r):
	    
		# code here
		def func(arr,l,r):
		    arr[l-1],arr[r-1]=arr[r-1],arr[l-1]
		    l+=1
		    r-=1
		    if l>r or l==r:
		        return arr
		    else:
		        
		        return func(arr,l,r)
		        
		return func(arr,l,r)
		        
		    