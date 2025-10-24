"""
# Python Set
- A **Set** is an **unordered collection** of **unique items**.
- Sets are defined using **curly braces `{}`**, with values **separated by commas**.
- Duplicate values are **automatically removed**.
- Sets are **mutable** (you can add or remove elements), 
- but the elements themselves must be **immutable** (e.g., numbers, strings, tuples).
- Sets can be used to perform mathematical set operations like union, intersection, symmetric difference, etc.

Note:
- Sets cannot be indexed.
"""
from collections import Counter
from collections import defaultdict
class Hashing:

    def set_basic_operations(self):
        # empty set
        my_set = set()  # ✅ Correct way to create an empty set
        print(type(my_set))
        my_set = {1, 2, 4}
        print(type(my_set))
        print("Initial set:", my_set)

        print("Adding elements into the set")
        my_set.add(3)
        my_set.add(4)  # duplicate, will be ignored
        my_set.add(5)

        print("Set after additions:", my_set)

        # print(my_set[1])  # ❌ Indexing not allowed
        # my_set.remove(9) # it will give error if key is not present 
        my_set.remove(5)
        print("Set after removing 5:", my_set)
        my_set.discard(7) # do not throw the erro 
        print("will not delet anything if key is not present ",my_set)

    def se_union(s1,s2):
        print(s1 | s2)
        return s1.union(s2)
    
    def list_freq_count(self,list) :
            return len(Counter(list))
    
    def count_distinct(self,lst):
        return len(set(lst))
    
    def element_frequencies_using_couter(self,list):
         return dict(Counter(list))
    
    def frq_count_dic(self, lst):
        freq_map = {}  
        for num in lst:
            freq_map[num] = freq_map.get(num, 0) + 1 
        return freq_map  
    
    def intersection_unsorted_list_set(slef,lst1:list,lst2:list):
         return list(set(lst1) & set(lst2))
    
    def list_intersection_with_duplicates(self,lst1, lst2):
        freq_map = Counter(lst1)  
        result = []

        for num in lst2:
            if freq_map[num] > 0:
                result.append(num)
                freq_map[num] -= 1  # Reduce count to avoid over-counting

        return result
    
    def union(self,nums1, nums2):
        """
        Union of two unsorted arrays
        Time: O(n + m) where n, m are lengths of arrays
        Space: O(n + m) for the hash set
        
        Returns all unique elements from both arrays
        """
        return list(set(nums1) | set(nums2))
    # Alternative approach maintaining order of first occurrence
    def union_ordered(self,nums1, nums2):
        """
        Union preserving order of first occurrence
        Time: O(n + m)
        Space: O(n + m)
        """
        seen = set()
        result = []
        
        for num in nums1 + nums2:
            if num not in seen: # O(1) operation
                result.append(num)
                seen.add(num)
        
        return result

    def has_pair_with_sum(self,arr, target):
        """
        Check if pair exists with given sum in unsorted array
        Time: O(n)
        Space: O(n)
        """
        seen = set()
        for num in arr :
            complement = target-num 
            if complement in seen:
                return True
            seen.add(num)
        return False
    
    def find_pair_with_sum(self,arr,target):
        """
        Return the actual pair if exists
        Time: O(n)
        Space: O(n)
        """
        seen = set()
        for num in arr :
            copliment = target-num
            if copliment in seen:
                return [copliment,num]
            seen.add(num)
        return None
    
    def find_all_pairs_with_sum(self,arr,target):
        """
        Find all unique pairs with given sum
        Time: O(n)
        Space: O(n)
        """
        seen = set()
        pairs = set()
        for num in arr :
            compliment = target - num
            if compliment in seen:
                pair = tuple(sorted([compliment,num]))
                pairs.add(pair)
            seen.add(num)
        return list(pairs)

    def has_zero_sum_subarray(self,arr):
        """
        Check if subarray with zero sum exists
        Time: O(n)
        Space: O(n)
        
        Key insight: If cumulative sum repeats, subarray between 
        those positions has sum = 0
        
        Two cases handled:
        1. cumulative_sum becomes 0 → subarray from start to current index = 0
        2. cumulative_sum repeats → subarray between repeated positions = 0
        """
        cumulative_sum = 0
        sum_set = {0}  # Include 0 for subarrays starting from index 0
        for num in arr :
            cumulative_sum += num
            if cumulative_sum in sum_set:
                return True
            sum_set.add(cumulative_sum)
        return False

    def find_zero_sum_subarray(self,arr):
        """
        Return indices of first zero sum subarray
        Time: O(n)
        Space: O(n)
        """
        cumulative_sum = 0
        sum_map = {0: -1}  # sum -> index mapping
        for i , num in enumerate(arr):
            cumulative_sum += num
            if cumulative_sum in sum_map :
                start = sum_map[cumulative_sum]+1
                end = i
                return (start ,end)
            sum_map[cumulative_sum] = i
        return None
    
    def has_subarray_with_sum(self,arr,sum):
        """
        Check if subarray with given sum exists
        Time: O(n)
        Space: O(n)
        
        Uses cumulative sum approach similar to zero sum problem
        """
        commulitive_sum = 0
        sum_set = {0}
        for num in arr :
            commulitive_sum += num
            if (commulitive_sum - sum) in sum_set :
                return True
            sum_set.add(commulitive_sum)
        return False
    
    def find_subarray_with_sum(self,arr,sum):
        """
        Find first subarray with given sum - returns indices
        Time: O(n)
        Space: O(n)
        """
        cummulative_sum = 0
        sum_map ={0,-1}
        for i,num in enumerate(arr) :
            cummulative_sum += num
            if (cummulative_sum -sum) in sum_map:
                start = sum_map[cummulative_sum]+1
                end = i
                return(start,end)
            sum_map[cummulative_sum] = i

        return None

    def longest_subarray_zeros_ones(self, arr):
        """
        Find longest subarray with equal number of 0s and 1s
        Time: O(n)
        Space: O(n)
        
        KEY INSIGHT: Transform problem to "longest subarray with sum = 0"
        Replace 0 with -1, then equal 0s and 1s means sum = 0
        """
    # Transform: 0 -> -1, 1 -> 1
    # Equal 0s and 1s means sum = 0
        prefix_sum = 0
        index_map = {0,-1} # # Store first occurrence of sum (initially at index -1)
        max_length = 0
        for i,num in enumerate(arr) : 
            prefix_sum += 1 if num ==1 else -1 
            if prefix_sum   in index_map :
                max_length = max(max_length,i-index_map[prefix_sum])
            else :
                index_map[prefix_sum] = i
        return max_length

    def longest_common_span_same_sum(self,arr1, arr2):
        """
        Find the longest common span in two binary arrays with the same sum.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        
        Args:
            arr1, arr2: Binary arrays of same length
        
        Returns:
            Length of longest common span with same sum

            approach:
        """
        n = len(arr1)
        if n == 0:
            return 0
        # create diffrence array : arr1[i]-arr2[i]
        diff = [arr1[i] - arr2[i] for i in range(n)]
        max_length= 0
        prefix_sum = 0
        index_map = {0,-1}

        for i in range(diff) :
            prefix_sum += diff[i] 
            if prefix_sum in index_map:
                max_length = max(max_length,i-index_map[prefix_sum])
            else:
                index_map[prefix_sum] = i

        return max_length
    
    def count_distinct_in_windows(arr, k):
        freq_map = defaultdict(int)
        result = []

        # Process the first window
        for i in range(k):
            freq_map[arr[i]] += 1
        result.append(len(freq_map))

        # Slide the window
        for i in range(k, len(arr)):
            # Remove element going out of the window
            outgoing = arr[i - k]
            freq_map[outgoing] -= 1
            if freq_map[outgoing] == 0:
                del freq_map[outgoing]

            # Add new element
            incoming = arr[i]
            freq_map[incoming] += 1

            result.append(len(freq_map))

        return result
    

    def more_than_n_by_k(self, arr, k):
        """
        ✅ Find all elements that appear more than n/k times.

        Time: O(n)
        Space: O(n)
        """
        n = len(arr)
        freq_map = defaultdict(int)
        result = []

        # Step 1: Count frequencies
        for num in arr:
            freq_map[num] += 1

        # Step 2: Check which elements occur > n/k times
        for key, count in freq_map.items():
            if count > n // k:
                result.append(key)

        return result




def main():
    print("Hello from python-dsa!")
    hash = Hashing()
    hash.set_basic_operations()
    print("freq count in list is ",hash.list_freq_count([1, 2, 2, 3, 4, 4, 5]))
    print("freq count in list is ",hash.count_distinct([1, 2, 2, 3, 4, 4, 5]))
    arr = [1, 2, 2, 3, 4, 4, 5, 1, 3, 3]
    print("Frequency count using counter : ",hash.element_frequencies_using_couter(arr))  
    print("Frequency count using counter : ",hash.frq_count_dic(arr))  
    a = [4, 9, 1, 17, 11, 26, 28, 54, 69]
    b = [9, 9, 74, 21, 45, 11, 63, 28, 26]
    print('Intersection of 2 list using set : ',hash.intersection_unsorted_list_set(a,b))
    print('Intersection of 2 list using set : ',hash.list_intersection_with_duplicates(a,b))
    # Test cases
    arr = [1, 4, 45, 6, 10, -8]
    target = 16

    print(hash.has_pair_with_sum(arr, target))      # True
    print(hash.find_pair_with_sum(arr, target))     # [6, 10]
    print(hash.find_all_pairs_with_sum([1, 5, 7, -1, 5], 6))  # [(1, 5), (-1, 7)]

    # Edge cases
    print(hash.has_pair_with_sum([1, 2, 3], 7))     # False
    print(hash.has_pair_with_sum([3, 3], 6))        # True (same element twice)
    # Example Usage
    arr = [0, 1, 0, 1, 1, 0, 0, 1]
    print(hash.longest_subarray_zeros_ones(arr))  # Output: 6 (From index 1 to 6)

        # Example Usage
    arr1 = [0, 1, 0, 1, 1, 1, 1]
    arr2 = [1, 1, 1, 0, 0, 1, 1]
    print(hash.longest_common_span_same_sum(arr1, arr2))  # Output: 4 (Longest span where sums match)
    arr = [3, 1, 2, 2, 1, 2, 3, 3]
    k = 4
    print("Elements occurring more than n/k times:", hash.more_than_n_by_k(arr, k))
    

if __name__ == "__main__":
    main()
