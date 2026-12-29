# Hàm trộn 

def merge(left,right):
    result = []
    i = 0 
    j = 0 
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1 
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result 


x = merge([10,14,29],[13,37])
print(x[1])


# Chia để trị 
def merge_sort(a):
    if len(a) <= 1: 
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left,right)


arr_1 = [5,8,11]
arr_2 = [3,4,7,9]

result = []
j = 0 
i = 0 
while i < len(arr_1) and j < len(arr_2):
    if arr_1[i] <= arr_2[j]:
        result.append(arr_1[i])
        i += 1
    else:
        result.append(arr_2[j])
        j += 1 

result.extend(arr_1[i:])
result.extend(arr_2[j:])
print(result)
