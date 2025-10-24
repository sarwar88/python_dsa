
def merge_sorted_arrays(arr1,arr2):
    i,j = 0,0
    merge = []
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            merge.append(arr1[i])
            i += 1
        else :
            merge.append(arr2[j])
            j += 1
    merge.extend(arr1[i:])
    merge.extend(arr2[j:])
    return merge

def intersection_unique(arr1,arr2):
    i,j = 0,0
    result = []
    while i < len(arr1) and j < len(arr2):
        if i > 0 and arr1[i] == arr1[i-1]:
            i +=1
            continue
        if arr1[i] < arr2[j]:
            i += 1
        elif arr1[i] > arr2[j]:
            j += 1
        else:
            result.append(arr1[i])
            i += 1
            j += 1
    return result

def intersection_unique_set(arr1,arr2):
    return sorted(list(set(arr1) & set(arr2)))

def union_two_sorted_array(arr1,arr2):
    i , j = 0, 0
    result = []
    while i < len(arr1) and j < len(arr2):
        if i >0 and arr1[i] == arr1[i-1]:
            i += 1
            continue
        if j > 0 and arr2[j] == arr2[j-1]:
            j = j +1
            continue
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        elif arr1[i] > arr2[j]:
            result.append(arr2[j])
            j +=1
        else:
            result.append(arr1[i])
            i += 1
            j += 1
    while i < len(arr1):
        if i == 0 or arr1[i] != arr1[i-1]:
            result.append(arr1[i])
        i += 1
    while j < len(arr2):
        if j == 0 or arr2[j] != arr2[j-1]:
            result.append(arr2[j])
        j += 1
    return result

def union_sorted_set(arr1,arr2):
    return sorted(list(set(arr1) | set(arr2)))

def hoare_partiion(arr,low,high):

    pivot = arr[low]
    i = low-1
    j = high +1 
    while True:
        i += 1
        while arr[i] < pivot:
             i += 1
        j = j-1
        while arr[j]> pivot:
            j = j-1
        if i >= j:
            return j
        arr[i] , arr[j] = arr[j] , arr[i]

def quick_sort_using_hoars_partion(arr,low,high):
    if(low< high):
        p = hoare_partiion(arr,low,high)
        quick_sort_using_hoars_partion(arr,low,p)
        quick_sort_using_hoars_partion(arr,p+1,high)

def two_pointer_zero_one_sort(arr):
    low,high = 0, len(arr)-1
    while low < high:
        # push low forward while it's already 0
        while low < high and arr[low] == 0:
            low = low +1 
        # push high backward while it's already 1
        while low < high and arr[high] == 1:
            high = high -1 
        # now arr[low] == 1 and arr[high] == 0 → swap
        if low < high :
            arr[low] , arr [high] =  arr [high] ,arr[low] 
            low += 1
            high -= 1
    return arr

def zeor_one_sort(arr):
    low , high = 0 , len(arr)-1
    while low< high:
        if arr[low] == 1 and arr[high]==0:
            arr[low] , arr[high] = arr[high] , arr[low]
            low = low+1
            high = high-1
        elif arr[low] == 0:
            low = low + 1
        elif arr[high] == 1:
            high = high - 1
    return arr

def dutch_nationa_flag(arr):
    low , mid , high = 0 , 0, len(arr)-1
    while mid <= high:
        if arr[mid] == 0:
            arr[low] , arr[mid] = arr[mid],arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        elif arr[mid] == 2:
            arr[mid] , arr[high] = arr[high], arr[mid]
            high -= 1
    return arr

def min_diff(arr):
    arr.sort()
    min_diff = float("inf")
    for i in range(1,len(arr)):
        min_diff = min(min_diff,arr[i]-arr[i-1])
    return min_diff

def min_chocolate_difference(arr,m):
    if not arr or m<=0 :
        return None
    if len(arr) < m :
        return None
    if m == 1 :
        return 0
    min_diff = float('inf')
    arr.sort()
   
    for i in range (len(arr)-m+1):
        diff = arr[i+m-1] - arr[i]
        min_diff = min(min_diff,diff)
    return min_diff



if __name__=="__main__":
    print('merged two sorted array :: ',merge_sorted_arrays([1,3,5], [2,4,6]))
    # Example
    a = [3, 5, 10, 10, 10, 15, 15, 20]
    b = [5, 10, 10, 15, 20]
    print('intersection of 2 sorted array is : ',intersection_unique(a, b))   # [5, 10, 15, 20]
    print('intersection of 2 sorted array is using set : ',intersection_unique_set(a, b))   # [5, 10, 15, 20]
    a = [1, 2, 2, 3, 5, 10]
    b = [2, 2, 4, 5, 6, 10, 12]
    print('union of 2 sorted array is : ',union_sorted_set(a, b))   # [1, 2, 3, 4, 5, 6, 10, 12]
    print('union of 2 sorted array is : ',union_two_sorted_array(a, b))   # [1, 2, 3, 4, 5, 6, 10, 12]
        # Example usage
    arr = [8, 4, 7, 3, 9, 2, 6, 5]
    quick_sort_using_hoars_partion(arr, 0, len(arr) - 1)
    print("Sorted Array using quick_sort_hoare_partin:", arr)  # Output: [2, 3, 4, 5, 6, 7, 8, 9]
        # Example Usage:
    arr = [1, 0, 1, 1, 0, 0, 1]
    sorted_arr = two_pointer_zero_one_sort(arr)
    print("Zero one Sorted  Array is :", sorted_arr)  # Output: [0, 0, 0, 1, 1, 1, 1]
    print("Zero one Sorted  Array is :", zeor_one_sort( [1, 0, 1, 1, 0, 0, 1]))  # Output: [0, 0, 0, 1, 1, 1, 1]
    print('dutch national flag sorting ',dutch_nationa_flag([2, 0, 2, 1, 1, 0]))
    print('min diffrence is ',min_diff([3, 8, 15, 1]))  # Output: 2)
    chocolates = [12, 4, 7, 9, 2, 23, 25, 41, 30, 40]
    stdents = 5
    result = min_chocolate_difference(chocolates, stdents)
    print(f"Minimum difference: {result}")  # Output: 10

