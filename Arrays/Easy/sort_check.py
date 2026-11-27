#Check whether the array is sorted or not 
def check(arr) :
    for i in range(1,len(arr)) :
        if arr[i]<arr[i-1] :
            return False
    return True 

nums=[10,8,6,4]
print(check(nums))
#Time Complexity : O(n)
#Space Complexity : O(1)