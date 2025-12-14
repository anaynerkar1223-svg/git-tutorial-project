"""
n=int(input("Enter a number:"))
list=[]
p=int((n+1)/2)
for i in range (p):
    if i==0:
        for j in range (n):
            list.append(j+1)
    else:
        if i!=1:
            for j in range (i-1):
                list.append(list[(i-1)*n+j]-1)
        for j in range (i-1,n-i):
            list.append(4*i*n-(4+12*(i-1)+4*(i-2)*(i-1))+j)
        for j in range (n-i,n):
            list.append(list[(i-1)*n+j]+1)

for i in range (len(list)):
    print(list[i],end=" ")    
    """

n = int(input("Enter n: "))

arr = [0] * (n * n)

top = 0
bottom = n - 1
left = 0
right = n - 1

num = 1

while top <= bottom and left <= right:

    for col in range(left, right + 1):
        arr[top * n + col] = num
        num += 1
    top += 1

    for row in range(top, bottom + 1):
        arr[row * n + right] = num
        num += 1
    right -= 1

    if top <= bottom:
        for col in range(right, left - 1, -1):
            arr[bottom * n + col] = num
            num += 1
        bottom -= 1

    if left <= right:
        for row in range(bottom, top - 1, -1):
            arr[row * n + left] = num
            num += 1
        left += 1

print(arr)
