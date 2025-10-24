def largest_element_array(arr):
    
    if not arr :
        return None
    largest = arr[0]
    for i in range(1,len(arr)):
        if arr[i] > largest :
            largest = arr[i]
    return largest

def second_largest_in_array(arr):
    second_largest = None
    largest = arr[0]
    if not arr or len(arr)< 2:
        return -1
    for num in arr[1:] :
        if num > largest:
            second_largest = largest
            largest = num
        elif num < largest and (second_largest is None or num > second_largest ):
            second_largest = num
    return second_largest if second_largest is not None else -1

def isArraySorted(arr) :
    if not arr or len(arr)<2 :
        return True
    
    for i in range(1,len(arr)):
        if arr[i] < arr[i-1]:
            return False
    return True
def reverseArray(arr,low,high):
    if not arr or len(arr) < 2 :
        return arr
    while low<= high:
        arr[low],arr[high] = arr[high],arr[low]
        low += 1
        high -= 1
    return arr

def remove_duplicates_from_sorted_array(arr):
    if not arr :
        return []
    index = 1
    for i in range(1,len(arr)):
        if arr[i] != arr[index-1]:
            arr[index] = arr[i]
            index += 1
    return arr[:index] 

def move_zero_end(arr):

    index = 0
    for i in range(len(arr)):
        if arr[i] !=0:
            arr[i], arr[index] = arr[index],arr[i]
            index +=1
    return arr

def left_rotate_by_one(arr):
    """
    left rotate means we take element from head and put to rare end of array 
    """
    temp = arr[0]
    for i in range(1,len(arr)):
        arr[i-1] = arr[i]
    arr[-1] = temp
    return arr
    
def left_rotate_array_by_d(arr,d):
    """here we reverse first d array and then remaing array,this is in place and optimize way"""
    n = len(arr)
    d = d % n
    reverseArray(arr,0,d-1)
    reverseArray(arr,d,n-1)
    reverseArray(arr,0,n-1)
    return arr

def rotate_array_by_d_pythonic(arr,d) : 
    if not arr :
        return []
    d = d % len(arr)
    return  arr[d:] + arr[:d]

def right_rotate_by_one(arr):
    """in right rotate we take element from end and put to frunt"""
    temp = arr[-1]
    for i in range(len(arr)-1, 0,-1):
        arr[i] = arr[i-1]
    arr[0] = temp
    return arr

def right_rotate_by_d(arr,d):
    """
    1. Reverse the whole array
    2. Reverse the first d elements
    3. Reverse the remaining n-d elements

    """
    if not arr :
        return []
    n = len(arr)
    d = d % n
    reverseArray(arr,0,n-1)
    reverseArray(arr,0,d-1)
    reverseArray(arr,d,n-1)
    return arr

def max_diffrence_in_array_element(arr):

    if not arr or len(arr) < 2:
        return None
    max_dif = arr[1]-arr[0]
    min_value = arr[0]
    for i in range(1,len(arr)):
        max_dif = max(max_dif,arr[i]-min_value)
        min_value = min(min_value,arr[i])
    return max_dif

def feq_soted_array(arr):
    if not arr :
        return {}
    count = 1
    freq = {}
    for i in range(1,len(arr)):
        if arr[i] == arr[i-1]:
            count +=1
        else:
            freq[arr[i-1]] = count
            count = 1
    freq[arr[-1]] = count
    return freq

    
def max_profit_single_tx(prices):
    if not prices or len(prices) < 2:
        return 0
    if prices == sorted(prices,reverse=True):
        return 0
    min_price = prices[0]
    max_profit = 0
    for price in prices[1:]:
        min_price = min(price,min_price)
        profit = price-min_price
        max_profit = max(max_profit,profit)
    return max_profit

def max_profit_multiple_tx(prices):
    if not prices or len(prices) < 2:
        return 0
    profit = 0 
    for i in range(1,len(prices)):

        if prices[i] > prices[i-1]:
            profit += prices[i]-prices[i-1]
    return profit

def trap(hight):
    if not hight  or len(hight) < 3 :
        return 0
    left ,right = 0 ,len(hight)-1
    lmax , rmax = hight[left],hight[right]
    trap = 0 
    while left < right :
        if hight[left] < hight[right]:
            left = left +1 
            lmax = max(lmax,hight[left])
            trap += max(0,lmax-hight[left])
        else:
            right -=1
            rmax = max(rmax,hight[right])
            trap += max(0,rmax-hight[right])
    return trap

def consucative_ones(arr) :
    if not arr:
        return 0
    currnt_count = 0
    max_count = 0 
    for num in arr :
        if num == 1 : 
            currnt_count += 1
            max_count = max(currnt_count,max_count)
        else:
            currnt_count = 0
    return max_count

def max_sub_array_sum(arr):
    cur_sum = max_sum = arr[0]
    for num in arr[1:]:
        cur_sum = max(num,cur_sum+num)
        max_sum = max(max_sum,cur_sum)
    return max_sum

def max_circular_sum(arr):

    if not arr :
        return None
    max_linear_sum = max_sub_array_sum(arr)
    if max_linear_sum < 0 or len(arr) == 1 :
        return max_linear_sum
    arr_sum = sum(arr)
    min_sum = max_sub_array_sum([-num for num in arr])
    max_circular_sum = arr_sum + min_sum
    return max(max_circular_sum,max_linear_sum)


def is_sub_array_sum(arr,sum):

    start = 0
    currnet_sum = 0
    for end in range(0,len(arr)):
        currnet_sum = currnet_sum + arr[end]
        while currnet_sum > sum :
            currnet_sum -= arr[start]
            start += 1
        if currnet_sum == sum :
            return True
    return False

def is_pair_sum_equal_to_given_sum_in_sorted_array(arr,sum):
    if not arr :
        return False
    left ,right = 0, len(arr)-1
    while left < right :
        if arr[left] + arr[right] == sum:
            return left,right
        elif  arr[left] + arr[right]  < sum:
            left += 1
        else :
            right -= 1
    return None

def findEqilibrum(arr):
    if not arr :
        return -1
    left_sum = 0
    right_sum = sum(arr)
    for i , num in enumerate(arr):
        right_sum -= num
        if right_sum == left_sum :
            return i
        left_sum += num
    return -1
    


    
            

























if __name__ =="__main__":
    arr = [1,4,2,11,7,0]
    print("largest element of the array :",largest_element_array(arr))
    print("2nd  largest of the array :",second_largest_in_array(arr))
    print("Chek givin array is sorted or not :",isArraySorted(arr))
    print("Chek givin array is sorted or not :",reverseArray(arr,0,len(arr)-1))
    print('array after removing duplication ',remove_duplicates_from_sorted_array([1,1,2,2,3,4,4,5])) 
    print('move zero to end ',move_zero_end([1,1,0,2,3,0,4,5]))  
    print('left rotate array by one : ',left_rotate_by_one([1,2,3,4,5]))  # [2,3,4,5,1]
    print('left rotate array by one : ',left_rotate_array_by_d([1,2,3,4,5],2))  # [3, 4, 5, 1, 2]
    print('right rotate array by d : ',right_rotate_by_d([1,2,3,4,5],2))  # [4, 5, 1, 2, 3]
    print('max diff in the array element is  : ',max_diffrence_in_array_element([1,2,9,4,15]))  # [4, 5, 1, 2, 3]
    print('frequency of element in sorted array ',feq_soted_array([1,1,2,2,3,4,4,5])) 
    prices = [7, 1, 5, 3, 6, 4]
    print("max_profit_single_tx:", max_profit_single_tx(prices))
    print("max_profit_multiple_tx:", max_profit_multiple_tx(prices))
    height = [0,1,0,2,1,0,1,3,2,1,2,1]
    print("Trapped Water:", trap(height))  # Output: 6
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("Maximum Subarray Sum:", max_sub_array_sum(arr))  # Output: 6 (subarray [4, -1, 2, 1])
    print('max circular sum array ',max_circular_sum([5, -2, 3, 4]))   
    nums = [4, 2, 7, 1, 9, 3]
    k = 10
    print('is sub array sum available  ',is_sub_array_sum(nums,k))     
    print('is pair array sum available  ',is_pair_sum_equal_to_given_sum_in_sorted_array(nums,k))   
    print('print equlibrim in the aray ',findEqilibrum([-7, 1, 5, 2, -4, 3, 0])) 




 