#range (start,stop+1,step) =(0,step+1,1)
'''for i  in range (5,96,5):

    print(i)'''
"""n = int(input("enter the number: "))
for i in range(1,21):
    print(f"{n}*{i}={n*i}")"""
"""for i in range(10):
    if i==5:
        continue
       # break #same like  for continue also

    print(i)
else:
    print("end of the numberr")"""
'''pin=12345
for i in range(5):
    user_pin=int(input("enterr the number:"))
    if user_pin ==pin:
        print("login successfully")
        break
    else:
        print("'''
'''def insertion_sort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        #shifting the elements
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key
        return arr
arr=[9,4,2,7]
print(insertion_sort(arr))'''
"""def insertion_sort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=i
            arr[j+1]=key
        return arr
arr=[1,3,5,7]
print(insertion_sort(arr))"""
"""def insertion_sort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=i
            arr[j+1]=key
        return arr
arr=[13,87,99,36]
print(insertion_sort(arr))"""
"""def insertion_sort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=i
            arr[j+1]=key
        return arr
arr=[8,2,9,1]
print(insertion_sort(arr))"""
'''def insert_into_sort(arr,x):
    arr.append(0)
    i=len(arr)-2
    while i>=0 and arr[i]>x:
        arr[i+1]=arr[i]
        i-=1
        arr[i+1]=x
    return arr
arr=[1,3,5,7]
x=4
print(insert_into_sort(arr,x))'''
'''
def insertion_sort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key
        return arr   
arr=[1,8,9,3]
print(insertion_sort(arr))'''
#patterns
"""
n=int(input("enter the size  :")) 

for i in range(n):
    for j in range(n-i):
        print(i+j+1,end=" ")
    print() 
"""        
"""
n=int(input("enter the size :"))
c=1
for  i in range(n):
    for j in range(i+1):
        print(c,end=" ")
        c+=1
    print()    
"""
#factioral
"""
def factorial(n,fact):
    if n==0:
        return fact
    return factorial(n-1,fact*n)
n=int(input("enter the size :"))
print(factorial(n,1))
"""
l=[1,2,3,4,5,6,7]
even = list(filter(lambda i:i%2==0,l))
square = list(map(lambda i:i*i,l))

print(even,square)


res = [i for i in range (2,21)]
print(res)