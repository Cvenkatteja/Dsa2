"""def check_num(num):
    if num % 2 ==0:
        print("even")
    else:
        print("odd")
def main():
    num=int(input("enter the number:"))
    check_num(num)
main()  """  
#find the maximumof to numbeers 
"""def find_max(a,b):
    if a > b:
        print("maximum: ",a)
    else:
        print("maximum: ",b)
def main():
    a=int(input("enter the number:"))
    b=int(input("enter the  number:"))
    find_max(a,b)
main()  """  
#student garde decision
'''def check_grade(marks):


    if marks >= 90:
        print("grade is A+")
    elif marks >= 80:
        print("grade is A")
    elif marks >= 70:
        print ("grade is B+")
    elif marks >= 60:
        print("grade is B")
    else:
        print("fail of subject")
def main():
      
      marks=int(input("enter the marks:"))
      check_grade(marks)
main()'''
#couting probblems
"""
# even number from 1to n
def count_even(n):
    count = 0
    for i in range(1,n+1):
        if n % 2 ==0:
            count +=1
    return count
def main():
    n=int(input("enter the number: "))
    print("number of numbers: ",count_even(n))
main() """       
"""     
def count_digit(num):
    count = 0
    while num > 0:
        num """
    
"""def count_vowels(text):
    count = 0
    vowels="aeiou"
    for char in text:
        if char in vowels:
            count += 1
    return count
def main():
        text=input("enter the name:")

        print("number of vowels:",count_vowels(text))
main()"""
"""def  rev_text(text):
    reversed_text=" "
    for char in text:
        reversed_text=char+reversed_text
        print(reversed_text)
text =input("enter text:")
print("reversed_text:",rev_text(text))"""


"""def rev_text(text):
    reversed_text=" "

    for char in text:

        reversed_text=char+reversed_text
    
        return reversed_text

text=input("enter text:")
print("reveresd_text:",rev_text(text))"""
"""def is_prime(num):
    if num<=1:
        for i in range(2,num):
            if num%2==0:
                return False
    return True


def main():

    num=int(input("enter number: "))
    if  is_prime(num):
        print("it's is prime")
    else:
        print("it is not prime")
main()"""
"""def prime_check(num):
    if num <= 2==0:
        for i in range(2,num):
            if num%2==0:
                return False
    return True
def main():
    num=int(input("enter the number : "))
    if prime_check(num):
        print("it's is prime")
    else:
        print("it is not prime") 
main()"""
"""def is_odd(num):
    if num <=2 !=0:
        for i in range(2,num):
            if num%i!=0:
                return False
    return True
def main():
    num =int(input("enter the number:"))
    if is_odd(num):
        print("its is an odd")
    else:
        print("it is not odd")
main()"""
# finding of sum array
"""def count_sum(arr):
    total=0
    for num in arr:
        total+=num
    return total
arr=[1,2,3,4,5]
print("sum:",count_sum(arr))"""
#finding the digits in arary

"""def count_digit(arr):
    total = sum(arr)
    return len(str(total))
arr=[1,2,3,4,4,5,6,7]
print("count: ",count_digit(arr))"""
#finding the even arrays
"""for i in range (n):
    if n<=2:
         print("*",end=" ")"""
#finding binary search
"""def binary_search(arr,target):
    low = 0
    high = len(arr) - 1

    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        elif target<arr[mid]:#doubt part
            high =mid-1
        else:
            low=mid +1
    return-1
arr=[10,20,30,40,50]
target =90
print("element of index is found :",binary_search(arr,target))"""
#finding first_occurence
"""def first_occurence(arr,target):
    low =0
    high =len(arr)-1
    result =-1
    while low<=high:
        mid =(low+high)//2

        if arr[mid] == target:
            result =mid
            high =mid-1 #moving left
        elif target <arr[mid]:
            high =mid-1
        else:
            low = mid+1
    return result
arr = [10,20,20,30]
target = 20
print("element of index is found: ",first_occurence(arr,target))"""           
#finding the last occurence
"""def first_occurence(arr,target):
    low =0
    high =len(arr)-1
    result =-1
    while low<=high:
        mid =(low+high)//2

        if arr[mid] == target:
            result =mid
            high =mid+1 #moving right
        elif target <arr[mid]:
            high =mid-1
        else:
            low = mid+1
    return result
arr = [10,20,20,30]
target =20
print("element of index is found: ",first_occurence(arr,target))"""      

"""def search_rotated(arr,target):
    low=0
    high=len(arr) -1
    while low<=high:
        mid=(low+high)//2

    if arr[mid]==target:
       return mid
    if arr[low]<=arr[mid]:
        if arr[low] <=target<arr[mid]:
            high = mid -1
        else:
            low = mid +1
  #right sorted
    else:
        if arr[mid]<=target <=arr[mid]:
            low = mid+1
        else:
            high = mid-1
    return -1
arr = [4,5,6,7,0,1,2]
target = 6
print("index :",search_rotated(arr,target))"""
#merge two sort
'''def merge_two_sort(arr1,arr2):
    result =[]
    i=j=0
    while i < len(arr1) and j < len(arr2):
        if arr1[i]<arr2[j]:
            result.append(arr1[i])
            i+=1
        else:
            result.append(arr2[j])
            j+=1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result
arr1=[1,3,5]
arr2=[2,4,6]
print(merge_two_sort(arr1,arr2))'''

"""def first_accarance(arr,target):
    low=0
    high=len(arr)-1
    result=-1
    while low<=high:
        mid = (low+high)//2
        if arr[mid]==target:
            return mid
        if arr[low]<=arr[mid]:
            if arr[low]<= target<arr[mid]:
                high = mid-1
            else:
                low=mid+1
        else:
            if arr[mid]<=target<=arr[high]:
                low=mid+1
            else:
                high=mid-1
    return -1
arr=[2,3,4,5,6,7,9]
target=1
print("index",first_accarance(arr,target))"""
"""def merge_two_sort(arr1,arr2):
    result = []
    i=j=0
    while i<len(arr1) and j<len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i+=1
        else:
            result.append(arr2[j])
            j+=1
        result.extend(arr1[i:])
        result.append(arr2[j:])
        return result
arr1 =[54,78,98,67]
arr2 =[76,98,45,80]
print(merge_two_sort(arr1,arr2)) """

"""def  first_occurance(arr,target):
    low=0
    high=len(arr)-1
   # result=-1
    while low <= high:
        mid = (low+high)//2
        if arr[mid]==target:
            return mid
        if arr[low]<arr[mid]:
            if arr[low]<=target<=arr[mid]:
                high=mid-1
            else:
                low=mid+1
        else:
            if arr[mid]<=target<=arr[high]:
                low = mid+1
            else:
                high = mid-1
    return -1

arr=[17,28,38,9,3,7,4,2]
target=2
print("index:",first_occurance(arr,target))                           

def first_occurence(arr,target):
    low = 0
    high = len(arr) -1
    while low <= high :
        mid = (low+high)//2
        if  arr[mid]== target:
            return mid
        if arr[low] < arr[mid]:
            if arr[low]<=target<=arr[mid]:
                high =mid + 1
            else:
                 low =mid - 1
        else:
            if arr[mid] <=target<= arr[high]:
                low =mid -1
            else:
                high = mid+1
    return -1
arr=[12,3,4,5,6,7,8,9]
target=7
print("index:",first_occurance(arr,target))"""                        
"""        
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head =None

    def insert_at_beginning(self,data):
        new_node  = Node(data)
        new_node.next=self.head#correct linking
        self.head=new_node

    def insert_at_end(self,data):
        new_node = Node(data)

        if self.head is None:#fixed return
            self.head =new_node
            return
        
        temp=self.head
        while temp.next:
            temp =temp.next

        temp.next =  new_node #fixed

    def delete_from_beginning(self):
        if self.head:
            self.head = self.head.next

    def delete_from_ending(self):
        if self.head is None:
            return

        if self.head.next is None:
            self.head =None
            return
        

        temp = self.head

        while temp.next.next:
            temp = temp.next

        temp.next = None
    def search(self,key):
        temp =self.head
        while temp:
            if temp.data == key:
                return True
            temp =temp.next
        return False
        

    def display(self):
        temp =self.head #fixed
        while temp:
            print(temp.data,end="->")
            temp =temp.next #fixed
        print("None")

ll = LinkedList()

ll.insert_at_beginning(10)
ll.insert_at_beginning(5)
ll.insert_at_end(20)
ll.insert_at_end(30)

ll.display()   #5->10->20->30->None

print(ll.search(20)) #true


ll.delete_from_beginning()
ll.display() #10->20-> 30->None

ll.delete_from_ending()
ll.display() #10->20->None

class Node:
    def __init__(self, data):
        self.data = data
        self.head = None

class LinkedList:
    def __init__(self):
        self.head =None

    def insert_at_beginning(self, data):
        new_node =Node(data)
        if self.head is None:
            self.head =new_node
            return
    def insert_at_end(self, data):
        new_node =Node(data)
        if self.head  is None:
            self.head = new_node
            return
        temp=self.head
        while temp.next:
            temp =temp.next
        temp.next=new_node
    def delete_from_beginning(self):
        if self.head is None:
            self.head =self.head.next

    def delete_from_ending(self):
        if self.head is None:
            return
        if self.head.next is None:
            return
        temp = self.head
        while temp.next.next:
            temp =temp.next
        temp .next =None
    def search(self,key):
        temp =self.head
        while temp:
            if temp.data ==key:
                 return True
            temp  = temp.next
        return False
    def display(self):
        temp=self .head
        while temp:
            print(temp.data,end ="->")
            temp= temp.next
        print("None")
         
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def traverseAndPrint(head):
  currentNode = head
  while currentNode:
    print(currentNode.data, end=" -> ")
    currentNode = currentNode.next
  print("null")

node1 = Node(7)
node2 = Node(11)
node3 = Node(3)
node4 = Node(2)
node5 = Node(9)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
"""
#some what pending need to write
""" 
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class circularLinkedlist:
    def __init__(self):
        self.head =        



def insert_begin (Self,data):
    new_node =None(data)

    if self.head is None:
        self.head =new_node
        new_node.next =self.head
        return
    
    temp =self.head
    while temp.next != self.head
    temp= temp.next

    new_node.next=self.head
    temp.next =new_node
    self.head=new_node

    def insert_end(self, data):
        new_node =Node(data)

        if self.head is None:
            self.head= new_node
            new_node.next =self.head
            return
        
        temp=self.head
        while temp.next != self.head:
            temp=temp.next

            temp.next =new_node
            new_node = self.head

    def insert_at_position(self ,pos,data):
        if pos ==0:
            self.insert_begin(data)
            return

        new_node =Node(data)
        temp =self.head

       for _ in range(pos-1):
        temp=temp.next
        if temp==self.next:
            return
        
        new_node.next =temp.next
        temp.next = new_node

    def delete_begin(self):
        if self.head is None:
            return
        
        if self.head.next ==self.head:
            self.head =None
            return
        
        temp =self.head
        while temp.next != self.head:
            temp =temp .next

        temp.next = self.head.next
        self.head =self .head.next


    def delete_end(self):
        if self.head is None:
            return
        if self.head.next ==self.head:
            self.head =None
            return

        temp =self.head
        while temp.next.next != self.head:
            temp = temp.next

        temp.next = self.head

    def delete_value(self ,key):
         temp .next =self.head

    def delete_value(self, key):
        if self.head is None:
            return
        if self.head.data ==key:
            self.delete_begin()
            return

        temp=self.head
        while temp.next !=self.head:
            if temp .next.data == key:
                temp.next = temp.next.next
                return
            temp =temp.next
    
    def display(self):
        if self .head is None:
            return
"""
#stack

class stack:
    def __init__(self):
        self.stack=[]

    def push(self,data):
        self.stack.append(data)

    def pop(self):
        if self.is_empty():
            return "stack is empty"
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            return "stack is empty"
        return self.stack[-1]
    
    def size(self):
        return len(self.stack)
    
    def is_empty(self):
        return len(self.stack)==0

s = stack()

s.push(10)
s.push(20)
s.push(30)


print("top:",s.peek())
print("popped: ",s.pop())
print("size: ",s.size())
print("Is Empty:",s.is_empty())
                
#by using deqeue

from collections import deque
stack =deque()

stack.append(10)
stack.append(20)

print(stack)
stack.pop()

print(stack)
print(stack[-1])

#checking valid parthenss

def isvalid(s):
    stack =[]
    mapping = {')': '(','}':'{',']':'['}

    for ch in s:
        if ch in mapping:
            if not stack  or stack[-1] != mapping:
                return False
            stack.pop()
        else:
            stack.append(ch)
            return len(stack-1)
        










