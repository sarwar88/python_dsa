import heapq
from collections import Counter

def find_top_k(arr,k):
    if not arr:
        return None
    feq_map = Counter(arr)

    min_heap = []
    for num , freq in feq_map.items():
        heapq.heappush(min_heap,(freq,num))
        if len(min_heap)> k:
            heapq.heappop(min_heap)

    return [num for freq,num in min_heap]

def merge_k_sorted_arrays(arrays):
    if not arrays:
        return None
    min_heap =[]
    merged_array =[]
    # Step 1: Push the first element of each array into heap
    # Format: (value, array_index, element_index)
    for i in range(len(arrays)):
        heapq.heappush(min_heap,(arrays[i][0],i,0))

    # Step 2: Extract min and push next element from same array    
    while min_heap:
        val,arr_index,element_index = heapq.heappop(min_heap)
        merged_array.append(val)

        if element_index+1 < len(arrays[arr_index]):
            next_val = arrays[arr_index][element_index+1]
            heapq.heappush(min_heap,(next_val,arr_index,element_index+1))
    return merged_array




if __name__ =='__main__':
    nums = [3, 1, 3, 2, 2, 1, 3]
    k = 2
    print('Top k frequency element is ',find_top_k(nums,k))

    arrays =[
        [1,2,3],
        [3,4,5],
        [6,6,8]
    ]
    print('merged sorted array is ',merge_k_sorted_arrays(arrays))





