class Node :
    def __init__(self,data):
        self.data=data
        self.next=None


class LinkedListImpl :
    def __init__(self):
        self.head = None
        self.size = 0   
        
    def append(self,data):
        """Add a new node at the end of the list"""
        new_node = Node(data)
         # Step 2: Check if list is empty (head is None)
        if not self.head :
            self.head = new_node
        else:
            current = self.head
            while current.next :
                current = current.next
            current.next=new_node
        self.size += 1

    def display_itrative(self):
        """display itratively """
        if not self.head :
            return []
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        return "->".join(elements)




if __name__=='__main__':
        # Create a new linked list
    ll = LinkedListImpl()
    # Test append
    ll.append(1)
    ll.append(2)
    ll.append(3)
    print(ll.display_itrative())




    