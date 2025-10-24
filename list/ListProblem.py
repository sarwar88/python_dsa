def largest_element(arr):
    max_element = arr[0]
    for i in range(1,len(arr)):
        if arr[i] > max_element:
            max_element = arr[i]
    return max_element

def second_largest(arr):
    largest = arr[0]
    second_largest = None
    for i in range(1,len(arr)):
        if arr[i] > largest:
            second_largest = largest
            largest = arr[i]
        elif arr[i] < largest and (second_largest is None or arr[i] > second_largest): 
            second_largest = arr[i]
    return second_largest if second_largest is not None else -1

def is_sorted(arr):
    for i in range(1,len(arr)):
        if arr[i] < arr[i-1]:
            return False
    return True
def reverse_array(arr):
    start = 0
    end = len(arr) - 1
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1    
    return arr

def remove_duplicates_from_sorted_array(arr):
    index = 1
    for i in range(1,len(arr)):
        if arr[i] != arr[index-1]:
            arr[index] = arr[i]
            index += 1
    return index

def move_zero_to_end(arr):
    index = 0
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[index] , arr[i] = arr[i], arr[index]
            index += 1
    return arr

def left_rotate_by_one(arr):
    """
    left rotate means we take element from head and put to rare end of array 
    """
    if not arr :
        return arr
    
    temp = arr[0]
    for i in range(1,len(arr)):
        arr[i-1] = arr[i]
    arr[len(arr)-1] = temp
    return arr
def left_rotate_by_d(arr,d):
    """
    left rotate means we take element from head and put to rare end of array 
    """
    if not arr :
        return arr
    n = len(arr)
    d = d % n # Handle cases where d > n
    if d == 0:
        return arr

    arr[:] = arr[d:] + arr[:d]
    return arr

def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1

def left_rotate_by_d_in_place(arr,d):
    """
    left rotate means we take element from head and put to rare end of array 
    """
    if not arr :
        return arr
    n = len(arr)
    d %= n
    # Step 1: Reverse first d elements
    reverse(arr,0,d-1)
    # Step 2: Reverse remaining elements
    reverse(arr,d,n-1)
    # Step 3: Reverse entire array
    reverse(arr,0,n-1)
    return arr




if __name__ == "__main__":

    arr = [10, 20,20, 30, 40, 50]
    arr1 = [0,0,0,10,0,20]
    print("largest_element : ",largest_element(arr))
    print("second_largest : ",second_largest(arr))
    print("is_sorted : ",is_sorted(arr))
    print("reverse_array : ",reverse_array(arr))        
    print("remove_duplicates_from_sorted_array : ",remove_duplicates_from_sorted_array(arr))   
    print("move_zero_to_end : ",move_zero_to_end(arr1))
    print("left_rotate_by_one : ",left_rotate_by_one(arr))
    arr = [10, 20,20, 30, 40, 50]
    print("left_rotate_by_d : ",left_rotate_by_d(arr,2))
    arr = [10, 20,20, 30, 40, 50]
    print("left_rotate_by_d_in_place : ",left_rotate_by_d_in_place(arr,2))