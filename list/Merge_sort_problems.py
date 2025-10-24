def merge_sort(arr,left=0,right=None):
    """
    In-place merge sort implementation
    Time Complexity: O(n log n)
    Space Complexity: O(log n) - due to recursion stack
    """
    if right is None:
        right = len(arr)-1

    if left<right:
        mid = left+(right-left)//2
        merge_sort(arr,left,mid)
        merge_sort(arr,mid+1,right)
        merge(arr,left,mid,right)


def merge(arr,left,mid,right):
    """
    Merge function to combine two sorted subarrays
    arr[left...mid] and arr[mid+1...right]
    """
    # Calculate sizes of two subarrays
    n1 = mid-left+1
    n2 = right-mid
    # create temporory array 
    left_aaray = [0] * n1
    right_array = [0] * n2 
    for i in range(n1) :
        left_aaray[i] = arr[left+i]
    for j in range(n2):
        right_array[j] = arr[mid+j+1]

        # Merge the temporary arrays back into arr[left...right]
    i = 0  # Initial index of first subarray
    j = 0  # Initial index of second subarray
    k = left  # Initial index of merged subarray
     # Merge elements in sorted order
    while i < n1 and j < n2:

        if left_aaray[i] < right_array[j] :
            arr[k] = left_aaray[i]
            i += 1 
        else :
            arr[k] = right_array[j]
            j += 1
        k += 1
      # Copy remaining elements of left_arr[], if any
    while i < n1 :
        arr[k] = left_aaray[i]
        i += 1
        k += 1
    while j < n2 :
        arr[k] = right_array[j]
        j += 1
        k += 1

def merge_sorted_arrays(arr1,arr2):
    """
    Merge two sorted arrays into one sorted array
    Time Complexity: O(m + n)
    Space Complexity: O(m + n)
    """
    merged = []
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])
    return merged


def intersection_sorted_arrays(arr1, arr2):
    """
    Find intersection of two sorted arrays without duplicates.
    Time Complexity: O(m + n)
    Space Complexity: O(min(m, n))
    """
    intersect = []
    i = j = 0

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            i += 1
        elif arr1[i] > arr2[j]:
            j += 1
        else:
            # Only append if it's not already in the result
            if not intersect or intersect[-1] != arr1[i]:
                intersect.append(arr1[i])
            i += 1
            j += 1

    return intersect


def union_sorted_array(arr1,arr2):
    """
    Most efficient union of two sorted arrays - No code duplication
    Time Complexity: O(m + n) - single pass through both arrays
    Space Complexity: O(m + n) for result only
    """
    union = []
    i = j = 0
    def add_unique(element):
         """Helper to add element only if not duplicate"""
         if not union or union[-1] != element:
             union.append(element)

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            add_unique(arr1[i])
            i += 1
        elif arr1[i] > arr2[j]:
            add_unique(arr2[j])
            j += 1
        else:
            add_unique(arr1[i])
            i += 1
            j += 1
    while i < len(arr1):
        add_unique(arr1[i])
        i += 1

    while j < len(arr2):
        add_unique(arr2[j])
        j += 1
    return union



def count_inversions(arr: list[int]) -> int:

    def merge_sort_and_count(arr : list[int]) ->  tuple[list[int],int] :
        if len(arr) <= 1:
            return arr,0

        mid = len(arr) // 2
        left , inv_left = merge_sort_and_count(arr[:mid])
        right , inv_right= merge_sort_and_count(arr[mid:])
        merged , inv_split = merge_and_count(left,right)
        return merged , inv_left + inv_right + inv_split
    def merge_and_count(left : list[int],right: list[int])-> tuple[list[int], int]:
        merged = []
        i = j = inv_count = 0
        while i < len(left) and j < len(right) :

            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else :
                merged.append(right[j])
                j += 1
                inv_count += len(left) - i  # Count inversions
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged,inv_count
    _, total_inversion_count = merge_sort_and_count(arr)
    return total_inversion_count



if __name__ == "__main__" :
    # Test case 1
    arr1 = [10, 5, 30, 15, 7]
    print("Merege sort Original array:", arr1)
    merge_sort(arr1)
    print("Merege sort  Sorted array:", arr1)
    print()
    print("==========Merging 2 sorted Array Start ========")
    a = [1, 3, 5, 7]
    b = [2, 4, 6, 8, 10]
    merged_array = merge_sorted_arrays(a, b)
    print("Merged Sorted Array:", merged_array)
    print()
        # Example usage:
    arr1 = [1, 2, 2, 3, 4, 5]
    arr2 = [2, 2, 3, 5, 6]
    print("intersection of 2 sorted array is :",intersection_sorted_arrays(arr1, arr2))  # Output: [2, 3, 5]
    print()

    print('Union of two array is ',union_sorted_array(arr1,arr2))
    arr = [2, 4, 1, 3, 5]
    print("Inversion count:", count_inversions(arr))  # Output: 3



