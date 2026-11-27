#count sort in max algo O(n)
def max_product_of_three(array):
    n = 0 
    for idex in array: 
     n += 1 
    max_pro_1 = 1
    v = -1
    d = 0
    #best case or like that
    if n==0:
     return "no item in the array"
    elif n<3 and n>0:
        for item in array:
            max_pro_1*=item
        return max_pro_1
    
    max_val = array[0]
    min_val = array[0]
    i = 1
    while i < n:
        if array[i] > max_val:
            max_val = array[i]
        if array[i] < min_val:
            min_val = array[i]
        i += 1
    range_of_elements = max_val - min_val + 1

    count_size = range_of_elements
    count = [0] * count_size  
    output = [0] * n          

    i = 0
    while i < n:
        index = array[i] - min_val
        count[index] += 1
        i += 1

    i = 1
    while i < count_size:
        count[i] += count[i - 1]
        i += 1

    i = n - 1
    while i >= 0:
        index = array[i] - min_val
        count[index] -= 1
        output[count[index]] = array[i]
        i -= 1

    i = 0
    while i < n:
        array[i] = output[i]
        i += 1

    while v >= -3:
        max_pro_1 *= array[v]
        v -= 1

    max_pro_2 = array[-1]
    while d < 2:
        max_pro_2 *= array[d]
        d += 1

    if max_pro_2 >= max_pro_1:
        return max_pro_2
    else:
        return max_pro_1
#test only on integers
array=[1,2,3,-10,-15]
print(max_product_of_three(array))
