import heapq
from collections import Counter

def sort_k_sorted_array(arr, k):
    heap = []
    target_index = 0

    for i in range(k+1):
        heapq.heappush(heap, arr[i])

    for i in range(k+1, len(arr)):
        arr[target_index] = heapq.heappop(heap)
        heapq.heappush(heap, arr[i])
        target_index += 1

    while heap:
        arr[target_index] = heapq.heappop(heap)
        target_index += 1
    return arr

def buy_max_items(arr,sum):
    heapq.heapify(arr)
    count = 0
    total = 0

    while arr and total + arr[0] <= sum:
        total += heapq.heappop(arr)
        count += 1
    return count

def kth_largest(arr,k):

     # build min-heap from first k elements
     heap = arr[:k]
     heapq.heapify(heap)

    # process remaining elements
     for num in arr[k:]:
         # only replace if bigger than smallest in heap
         if num > heap[0]:
             heapq.heapreplace(heap,num)
     return heap[0]

def k_closest_elements(arr,k,x):
    max_heap = []
    for num in arr :
        dist = abs(num-x)
        # push (-dist, -num) to make it a max-heap by distance, then value
        heapq.heappush(max_heap,(-dist,-num))

        if len(max_heap) > k:
            heapq.heappop(max_heap)
    result = sorted([-num for _,num in max_heap])
    return result

def merge_k_sorted_arrays(arrays):

    min_heap = []
    result = []
    # Step 1: Push the first element of each array into heap
    # Format: (value, array_index, element_index)
    for i in range(len(arrays)):
        if arrays[i]:
            heapq.heappush(min_heap,(arrays[i][0],i,0))

      # Step 2: Extract min and push next element from same array
    while min_heap:
        val,arr_idx,elm_idx = heapq.heappop(min_heap)
        result.append(val)

        # If there's another element in the same array, push it
        if elm_idx+1 < len(arrays[arr_idx]):
            next_val = arrays[arr_idx][elm_idx+1]
            heapq.heappush(min_heap,(next_val,arr_idx,elm_idx+1))
    return result

def top_k_frequent(nums,k):

     # Step 1: Count frequency
    freq_map  = Counter(nums)

    # Step 2: Use a min-heap of size k

    min_heap = []

    for num , freq in freq_map.items():
        heapq.heappush(min_heap,(freq,num))
         # If heap grows beyond k, remove smallest frequency
        if len(min_heap) > k :
            heapq.heappop(min_heap)
     # Step 3: Extract just the numbers from heap
    return [num for freq,num in min_heap]









if __name__=='__main__':
    arr = [6, 5, 3, 2, 8, 10, 9]
    k = 3
    print('sorting of k sorted array is ',sort_k_sorted_array(arr,k))
    arr = [1, 12, 5, 111, 200, 1000, 10]
    S = 50
    print('buy max item with given sum : ',buy_max_items(arr, S))
    arr = [3, 2, 1, 5, 6, 4]
    k = 2
    print('kth largest element in the array : ',kth_largest(arr, k))
    arrays = [
    [1, 4, 5],
    [1, 3, 4],
    [2, 6]
    ]
    print('merge k sorted array ',merge_k_sorted_arrays(arrays))

    nums = [1,1,1,2,2,3,3,3,3,4]
    k = 2
    print('top k frequency element is ', top_k_frequent(nums, k))
