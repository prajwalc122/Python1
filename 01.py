def sequential_search(array,target):
    for i in range (len(array)):
        if array[i]==target:
            return i

    return -1

array=[10,20,30,40,50,60]
target=40

result=sequential_search(array,target)

if result != -1:
    print("element",target,"found at index",result)
