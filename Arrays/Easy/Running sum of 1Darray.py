# Given an array nums, return its running sum
def Run_sum(arr) :
    current_sum = 0
    run_sum=[]
    for i in range (0,len(arr)) :
        current_sum += arr[i]
        run_sum.append(current_sum)
    return run_sum

nums=[10, -10, 20, -20]
print(Run_sum(nums))




