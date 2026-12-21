
def majorityElement(arr):
    candidate = None
    count = 0
    for num in arr:
        if count ==0:
            candidate = num
        if candidate == num:
            count +=1
        else:
            count -=1
    return candidate
arr = [2,2,2,1,2,1,2,2,2,2,2]
print(majorityElement(arr))
