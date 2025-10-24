

def lomuto_partion(arr,low,high) :
    """
    Lomuto Partition Scheme for QuickSort
    Time Complexity: O(n) where n = high - low + 1
    Space Complexity: O(1)
   
    Chooses last element as pivot and partitions array such that:
   - Elements ≤ pivot are on the left
   - Elements > pivot are on the right
   - Returns the final position of pivot
   """
    pivot = arr[high]
    i = low-1
    for j in range(low,high):
        if arr[j] <= pivot:
            i += 1
            arr[i],arr[j] = arr[j],arr[i]
    # Place pivot in correct position
    arr[i+1],arr[high] = arr[high] ,arr[i+1]
    return i+1

def quick_sort_lomuto_partion(arr,low,high) :
    if low < high:
        p = lomuto_partion(arr,low,high)
        quick_sort_lomuto_partion(arr,low,p-1)
        quick_sort_lomuto_partion(arr,p+1,high)


def hoare_partion(arr,low,high) :
    left = low-1
    right = high+1
    pivot = arr[low]
    while True :
        left += 1
        while arr[left] < pivot:
            left += 1

        right -= 1
        while arr[right] > pivot:
            right -= 1
            
        if left >= right:
            return right
        
        arr[left],arr[right] = arr[right] , arr[left]

def quick_sort_hoare_partin(arr,low,high):
    if low < high :
        p = hoare_partion(arr,low,high)
        quick_sort_hoare_partin(arr,low,p)
        quick_sort_hoare_partin(arr,p+1,high)

def two_pointer_zero_one_sort(arr):

    low , high = 0 , len(arr) -1 
    while low < high:
        if arr[low] == 1 and arr[high] == 0:
            arr[low] , arr[high] = arr[high] , arr[low] 
            low += 1 
            high -= 1
        if arr[low] == 0:
            low += 1
        if arr[high] == 1:
            high -= 1
    return arr 

def sort_positive_negative(arr):

    low,high = 0,len(arr)-1
    while low < high :
        if arr[low] < 0:
            low += 1
        elif arr[high] >= 0:
            high -= 1
        else :
            # swap the value 
            arr[low] , arr[high] = arr[high],arr[low]
    return arr

def odd_even_sort(arr):
    if not arr or len(arr) <2 :
        return arr
    left = 0
    right = len(arr)-1
    while left < right :
        while left< right and arr[left] % 2 == 0 : 
            left += 1
        while left< right and arr[right] % 2 != 0 :
            right -= 1
        if left< right :
            arr[left] , arr[right] = arr[right],arr[left]
            left += 1
            right -= 1
    return arr

def dutch_national_flag(arr):

    if not arr and len(arr) < 3 :
        return arr
    low, mid, high = 0, 0, len(arr)-1
    while mid <=high:
        if arr[mid] == 0:
            arr[low],arr[mid] = arr[mid],arr[low]
            low += 1
            mid +=1
        elif arr[mid] == 1:
            mid += 1
        else : # arr[mid] ==2 
            arr[mid],arr[high] = arr[high],arr[mid]
            high -= 1


def min_difference(arr):
    """
    Find the minimum absolute difference between any two elements in the array.
    Algorithm: Sort first, then check consecutive pairs only.
    Time Complexity: O(n log n) - dominated by sorting
    Space Complexity: O(1) - if sorting in-place, O(n) otherwise
    Args:
        arr: List of integers
    Returns:
        int: Minimum absolute difference between any two elements 
    Raises:
        ValueError: If array has fewer than 2 elements
    """
    if not arr or len(arr) < 2:
        raise ValueError("Array must have at least 2 elements") 
    # Sort the array - this is the key optimization
    arr.sort()
    # Find minimum difference between consecutive elements
    min_diff = float('inf')
    for i in range(1,len(arr)):
        diff = arr[i] - arr[i-1]
        min_diff = min(min_diff,diff)
    return min_diff

def min_chocolate_difference(chocolates, students):
    """
    Find minimum difference between maximum and minimum chocolates 
    when distributing to m students.
    
    Problem: Given an array of chocolate packets and m students,
    distribute one packet to each student such that the difference
    between maximum and minimum chocolates is minimized.
    
    Algorithm: Sort + Sliding Window
    
    Time Complexity: O(n log n) - dominated by sorting
    Space Complexity: O(1) - in-place operations
    
    Args:
        chocolates: List of integers representing chocolate counts in packets
        students: Number of students (m)
        
    Returns:
        int: Minimum possible difference between max and min chocolates
        
    Raises:
        ValueError: If not enough packets for students
    """
    if not chocolates or students <= 0:
        raise ValueError("Invalid input: need chocolates and positive student count")
    
    if len(chocolates) < students:
        raise ValueError(f"Not enough packets ({len(chocolates)}) for students ({students})")
    
    if students == 1:
        return 0  # Only one student, no difference
        # Sliding window approach
    min_difference = float('inf')
    chocolates.sort()
    for i in range(len(chocolates)-students+1):

        diff = chocolates[i+students-1]-chocolates[i]
        min_difference = min(min_difference,diff)
    return min_difference


def merge_intervals(intervals : list[list[int]]) -> list[list[int]] :
    # intervals = [[1,3],[2,6],[8,10],[15,18]]
    if not intervals :
        return []
    
    # sort intervel by start time 
    intervals.sort(key = lambda x : x[0])
    merged = [intervals[0]]

    for curren in  intervals[1:]:
        last = merged[-1]
        if curren[0] <= last[1] : # overlap conditin 
            last[1] = max(last[1],curren[1])
        else:
            merged.append(curren)    

    return merged

def meet_max_guest(arr,dep):
    """
    ✅ Problem Statement:
    You are given two lists:
    - arr[] = arrival times of guests
    - dep[] = departure times of guests

    Each guest stays from arr[i] to dep[i] (inclusive of arrival, exclusive of departure).

    Objective:
    Find the maximum number of guests present at the same time.

    💡 Approach (Efficient - O(n log n)):
    - Sort both `arr` and `dep`.
    - Use two pointers: `i` (for arrivals), `j` (for departures).
    - Traverse the arrays:
        - If arr[i] <= dep[j]:
            - A new guest has arrived.
            - Increment current guests (`curr_guests`) and move to next arrival (i += 1).
        - Else:
            - A guest has left.
            - Decrement current guests (`curr_guests`) and move to next departure (j += 1).
    - Track the maximum value of `curr_guests` throughout the iteration.
    """
    n = len(arr)
    arr.sort()
    dep.sort()
    i = j = 0
    current_guest = max_guest = 0
    while i < n and j < n :
        if arr[i] <= dep[j]:
            current_guest += 1;
            max_guest = max(max_guest,current_guest)
            i += 1
        else :
            current_guest -= 1
            j += 1
    return max_guest





if __name__ == "__main__":
    arr = [10, 80, 30, 90, 40, 50, 70]
    quick_sort_lomuto_partion(arr, 0, len(arr) - 1)
    print("Sorted array using quick_sort_lomuto_partion:", arr)

    # Example usage
    arr = [8, 4, 7, 3, 9, 2, 6, 5]
    quick_sort_hoare_partin(arr, 0, len(arr) - 1)
    print("Sorted Array using quick_sort_hoare_partin:", arr)  # Output: [2, 3, 4, 5, 6, 7, 8, 9]

    # Example Usage:
    arr = [1, 0, 1, 1, 0, 0, 1]
    sorted_arr = two_pointer_zero_one_sort(arr)
    print("Zero one Sorted  Array is :", sorted_arr)  # Output: [0, 0, 0, 1, 1, 1, 1]

        # Example Usage:
    arr = [5, -3, 2, -8, -6, 7, -1, 9]
    sorted_arr = sort_positive_negative(arr)
    print("positive negative Sorted Array:", sorted_arr)

        # Example Usage:
    arr = [8, 3, 7, 5, 6, 4, 2]
    sorted_arr = odd_even_sort(arr)
    print("Odd even Partitioned Array:", sorted_arr)

    arr = [2, 0, 2, 1, 1, 0]
    dutch_national_flag(arr)
    print('dutch_national_flag sorting: ',arr)  # Output: [0, 0, 1, 1, 2, 2]

    arr = [3, 8, 15, 17]
    print('min diffrence in the array is : ',min_difference(arr))  # Output: 2 (difference between 15 and 17)

        # Example Usage
    chocolates = [12, 4, 7, 9, 2, 23, 25, 41, 30, 40]
    stdents = 5
    result = min_chocolate_difference(chocolates, stdents)
    print(f"Minimum difference: {result}")  # Output: 6

    intervals = [[1,3],[2,6],[8,10],[15,18]]
    print('merged interval : ',merge_intervals(intervals))  # Output: [[1, 6], [8, 10], [15, 18]]
    # Example usage
    arrival = [1, 3, 5]
    departure = [2, 6, 10]
    print("Maximum number of guests present at the same time:", max_guests(arrival, departure))  # Output: 2

        