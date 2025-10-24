# Node class
class Node:
    #list
    def __init__(self,data) :
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self) :
        self.head = None
        self.size = 0

    def append(self,data):
        """Add a new node at the end of the list"""
        new_node =  Node(data)
        # Step 2: Check if list is empty (head is None)
        if not self.head :
            self.head = new_node
            
        else:
            # If empty, make new node the head (first node)
             current = self.head
             while current.next: # Keep going until we find a node whose next is None
                 current = current.next
             current.next = new_node # Link the new node to the end
        self.size += 1

    def prepend(self,data):
        new_node = Node(data)
        new_node.next = self.head # New node points to the current head
        self.head = new_node # New node becomes the new head
        self.size += 1

    def insert(self,index,data):
        if index < 0 or index > self.size:
            raise IndexError("Value is out of range")
        if index == 0 :
            self.prepend(data)
        new_node = Node(data)

        current = self.head
        for i in range(index-1):
            current = current.next
         #first connect new node to linked list
        new_node.next = current.next
        #then connect the remaining node to main chain
        current.next = new_node
        self.size +=1
    
    def delete(self,data):
        """Delete first occurrence of data"""
        if not self.head :
            raise ValueError("List is empty")
        
        # Step 2: Special case - deleting head node
        if self.head.data == data:
            self.head = self.head.next
            self.size -= 1
            return
        
        # Step 3: Traverse to find node BEFORE the one to delete
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self.size -= 1
                return
            current = current.next
        # Step 5: Data not found in list
        raise ValueError(f"Data {data} not found in list")
    
    def delete_at_index(self,index):

        if index <0 or index > self.size:
            raise ValueError("Index is out of bound")
        
         # Step 2: Special case - deleting head node (index 0)
        if index == 0 :
            self.head = self.head.next
            self.size -=1
            return 
        # Step 3: Traverse to position just BEFORE the node to delete
        current = self.head
        for i in range(index-1): # itrate till befor index 
            current = current.next
        current.next = current.next.next
        self.size -= 1

    def find(self,data):
        """Find index of first occurrence of data"""
        if not self.head:
            raise ValueError("list is empty")
        current = self.head
        index = 0
        while current:
            if current.data == data:
                return index
            current = current.next
            index +=1
        return -1
    
    def get(self,index):
        """Get element at specific index"""
        if index<0 or index > self.size :
            raise IndexError("Index out of bond erro")
        if not self.head :
            raise ValueError("list is empty")
        current = self.head
        for i in range(index):
            current = current.next
        return current.data
    
    
    def is_empty(self):
        """Check if list is empty"""
        return self.head is None
    
    def length(self):
        """Get length of the list"""
        return self.size
    
    def reverse(self):
        """Reverse the linked list"""
        if not self.head:
            return
        prev = None
        current = self.head
        while current:
            # Step 3: Store next node before we lose reference
            next_temp = current.next
            # Step 4: Reverse the link - current now points backward
            current.next = prev
            # Step 5: Move pointers forward for next iteration
            prev = current
            current = next_temp
        # Step 6: Update head to point to new first node (which is prev)
        self.head = prev

    def reverse_iterative(self):
        if not self.head :
            return None
        prev = None
        current = self.head 
        while current:
            next_temp = current.next
            current.next = prev

            prev = current
            current = next_temp
        self.head = prev

    def reverse_recursive(self,current=None,prev=None):
        """Reverse the linked list using recursion without helper method"""

        # Handle first call - use head if no current node provided
        if  current is None and prev is None:
            current = self.head
        # Base case: if current is None, we've reached the end
        if current is None :
            self.head = prev
            return prev
        next_node = current.next
        current.next = prev
        return self.reverse_recursive(next_node,current)

    def display(self):
        """Display the list elements"""
        if not self.head:
            return "[]"
        
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements)
    
    def dispaly_iterative(self):
        """traverse the list itratively"""
        if not self.head:
            return "[]"
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        return "->".join(elements)
    
    def display_recursive(self, node):
        if not node:
            return
        print(node.data, end="")
        if node.next:
            print(" -> ", end="")
        self.display_recursive(node.next)

    def find_middle(self):
        """Find the middle node using two-pointer technique (Floyd's algorithm)"""
        if not self.head:
            return None
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data
    
    def get_nth_from_end(self,n):
        if not self.head :
            return 
        slow = self.head
        fast = self.head
        for _ in range(n):
            if not fast :
                return None
            fast = fast.next
        while fast:
            slow = slow.next
            fast = fast.next
        return slow.data if slow else None

    def remove_duplicates_sorted(self):
        if not self.head:
            return
        current = self.head
        while current and current.next :
            if current.data == current.next.data :
                current = current.next.next
            else:
                current = current.next

    
    

        


    
    def to_list(self):
        """Convert linked list to Python list"""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def __str__(self):
        """String representation of the list"""
        return self.display()
    
    def __len__(self):
        """Length of the list"""
        return self.size
    
    def __iter__(self):
        """Make the list iterable"""
        current = self.head
        while current:
            yield current.data
            current = current.next

# Example usage and testing
if __name__ == "__main__":
    # Create a new linked list
    ll = LinkedList()
    
    # Test append
    ll.append(1)
    ll.append(2)
    ll.append(3)
   # print(f"After appending 1, 2, 3: {ll}")
  
    ll.display_recursive(ll.head)
    print("\n=== Testing Middle Node Methods ===")
    print(ll.find_middle())

    print("\n=== reverse the linked list ===")
    ll.reverse_iterative()
    print(f"After reversing 1, 2, 3 will be as : {ll}")
       # Test recursive reverse
 # Create fresh list for recursive testing
    rec_ll = LinkedList()
    rec_ll.append(10)
    rec_ll.append(20)
    rec_ll.append(30)
    rec_ll.append(40)
     # Test recursive reverse
    rec_ll.reverse_recursive()
    print(f"After recursive reverse: {rec_ll.display()}")
    
    
    # # Test prepend
    # ll.prepend(0)
    # print(f"After prepending 0: {ll}")
    
    # # Test insert
    # ll.insert(2, 1.5)
    # print(f"After inserting 1.5 at index 2: {ll}")
    
    # # Test find
    # print(f"Index of 2: {ll.find(2)}")
    # print(f"Index of 5 (not found): {ll.find(5)}")
    
    # # Test get
    # print(f"Element at index 3: {ll.get(3)}")
    
    # # Test delete
    # ll.delete(1.5)
    # print(f"After deleting 1.5: {ll}")
    
    # # Test delete at index
    # ll.delete_at_index(0)
    # print(f"After deleting at index 0: {ll}")
    
    # # Test length
    # print(f"Length: {len(ll)}")
    
    # # Test iteration
    # print("Iterating through list:", end=" ")
    # for item in ll:
    #     print(item, end=" ")
    # print()
    
    # # Test reverse
    # ll.reverse()
    # print(f"After reversing: {ll}")
    
    # # Test conversion to list
    # print(f"As Python list: {ll.to_list()}")
    
    # # Test empty list
    # empty_ll = LinkedList()
    # print(f"Empty list: {empty_ll}")
    # print(f"Is empty: {empty_ll.is_empty()}")




        
        
        










                






