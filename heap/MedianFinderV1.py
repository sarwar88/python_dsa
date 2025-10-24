import heapq

class MedianFinderV1:

    def __init__(self):
        self.lower_half = [] # max heap (just store negatove number to achive max heap property)
        self.upper_half = [] # min heap 

    def add_number(self,num:int) -> None:

        #Step 1 first add the element to max heap 
        heapq.heappush(self.lower_half,-num)
        # Ste2 -Balance -> largest from left goes to right 
        heapq.heappush(self.upper_half,-heapq.heappop(self.lower_half))

         # Step 3: Balance heaps (lower_half can have 1 extra element)
        if len(self.upper_half) > len(self.lower_half):
            heapq.heappush(self.lower_half,-heapq.heappop(self.upper_half)) 

    def get_median(self) ->float:
        if len(self.lower_half) == len(self.upper_half):
            return (-self.lower_half[0]+self.upper_half[0]) / 2.0
        else:
            return - self.lower_half[0]
        
        
if __name__=="__main__":
    median = MedianFinderV1()
    stream = [9,1,5,6,8]

    for num in stream:
        median.add_number(num)
        print(f"Added: {num}, Current Median: {median.get_median()}")
    






