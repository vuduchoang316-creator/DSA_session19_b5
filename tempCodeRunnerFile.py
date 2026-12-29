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