# Maximum product of three numbers in one forward pass: O(n).
def max_product_of_three(array):
    n = 0 
    for idex in array: 
     n += 1  
    # Best case
    if n <= 3:
        max_pro = 1
        i = 0 
        while i < n:
            max_pro *= array[i]
            i += 1
        return max_pro
    else:
        # Second approach forward O(n)
        max1 = max2 = max3 = float('-inf')
        min1 = min2 = float('inf')
        for item in array:
            if item > max1:
                max3 = max2
                max2 = max1
                max1 = item
            elif item > max2:
                max3 = max2
                max2 = item 
            elif item > max3:
                max3 = item
            if item < min1:
                min2 = min1
                min1 = item
            elif item < min2:
                min2 = item

        max_pro_1 = max1 * max2 * max3
        max_pro_2 = max1 * min1 * min2

        if max_pro_1 >= max_pro_2:
            return max_pro_1
        else:
            return max_pro_2
array=[1,10,2,6,5,3]
print(max_product_of_three(array))
