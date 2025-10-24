import heapq

class MedianFinder:
    def __init__(self):
        self.left = []   # max heap (store negatives for Python's min-heap)
        self.right = []  # min heap

    def addNum(self, num: int) -> None:
        # Step 1: Push into max-heap (left)
        heapq.heappush(self.left, -num)

        # Step 2: Balance → largest from left goes to right
        heapq.heappush(self.right, -heapq.heappop(self.left))

        # Step 3: Ensure left heap is >= right heap in size
        if len(self.right) > len(self.left):
            heapq.heappush(self.left, -heapq.heappop(self.right))

    def findMedian(self) -> float:
        if len(self.left) > len(self.right):
            return -self.left[0]   # root of max heap
        else:
            return (-self.left[0] + self.right[0]) / 2.0

if __name__=='__main__':
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    print(mf.findMedian())  # 1.5
    mf.addNum(3)
    print(mf.findMedian())  # 2
