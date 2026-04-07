def sorting(arr,size):
    for i in range(0,size):
        for j in range(0,size):
            if arr[i]<arr[j]:
                temp=arr[i]
                arr[i]=arr[j]
                arr[j]=temp
    
    return arr



arr=[]
size=int(input("enter the size of array = "))


for i in range(0,size):
    element=int(input(f"enter the element of array {i} = "))
    arr.append(element)

print(sorting(arr,size))