

def binary_search(arr,target):

    low , high = 0 ,len(arr)-1
    while low <= high :
        mid = (low+high)//2 
        if arr[mid] == target:
            return mid
        elif target < arr[mid] :
            high = mid-1
        else :
            low = mid+1
    return -1

if __name__ == "__main__":

    print('is element found or not : ',binary_search([1, 3, 5, 7, 9, 11, 13, 15],9))








