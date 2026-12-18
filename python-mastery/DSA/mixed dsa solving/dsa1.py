# #find missing number
# nums=[2,1,4,0,5,6]
# n=len(nums)
# expectedSum=n*(n+1)//2
# actualSum=0
# for i in nums:
#     actualSum+=i
# print("the missing number is:", expectedSum-actualSum)    

# #reversing string using stack
# class Stack:
#   def __init__(self):
#     self.stack=[]

#   def push(self,item):
#     self.stack.append(item)

#   def pop(self):
#     if not self.is_empty():
#       return self.stack.pop()
#     return None

#   def is_empty(self):
#     return len(self.stack)==0

# def reverse_name(name):
#   stack=Stack()
#   for char in name:
#      stack.push(char)

#   reversed_name=""
#   while not stack.is_empty():
#     reversed_name+=stack.pop()
#   return reversed_name

# name=input("Enter your name: ")
# result=reverse_name(name)
# print("original name:", name)
# print("Reversed name: ", result)
  
#   #paranthesis balance checking
# def is_balanced(input_string):
#     stack=[]
#     pairs={')':'(', ']':'[', '}':'{'}
#     for char in input_string:
#         if char in '([{':
#             stack.append(char)
#         elif char in ')]}':
#             if not stack or stack[-1]!=pairs[char]:
#                 return False 
#             stack.pop()
#     return not stack

# input_string=input("enter a string: ")
# result=is_balanced(input_string)
# print("The balancing condition is :", result)       

# #basic operations using Doubly linked list
# class Node:
#    def __init__(self,data):
#       self.data=data
#       self.next=None
#       self.prev=None
# class DLL:
#    def __init__(self):
#       self.head=None
#    def insert_values(self, values):
#       for value in values:
#          newNode=Node(value)
#          if self.head is None:
#             self.head=newNode
#             newNode.next=newNode
#             newNode.prev=newNode
#          else:
#             tail=self.head.prev
#             newNode.next=self.head
#             newNode.prev=tail
#             tail.next=newNode
#             self.head.prev=newNode
#    def display(self):
#       if self.head is None:
#          print("list is empty")
#          return
#       current=self.head
#       while True:
#          print(current.data, end=" ")
#          current=current.next
#          if current==self.head:  
#             break     
#    def insert_after_value(self,data_after, data_to_insert):     
#       if self.head is None:
#          print("List is empty")
#          return
#       current=self.head
#       while True:
#          if current.data==data_after:
#             newNode=Node(data_to_insert)
#             newNode.next=current.next
#             newNode.prev=current
#             current.next.prev=newNode
#             current.next=newNode
#             print(data_to_insert, "is inserted after ", data_after)
#             return
#          current=current.next
#          if current==self.head:  
#             break
#       print("Value not found in the list")
#    def remove_by_value(self, data):
#       if self.head is None:
#          print("List is empty. Cannot remove data.")
#          return
#       current=self.head
#       while True:
#          if current.data==data:
#             if current.next==current:
#                self.head=None
#             elif current==self.head:     
#                self.head=current.next
#                current.prev.next=current.next
#                current.next.prev=current.prev
#             else:     
#                current.prev.next=current.next
#                current.next.prev=current.prev
#             print(data, "is removed from the list.")
#             return
#          current=current.next
#          if current==self.head:
#             break
#       print(data, "is not found in the list to remove.")  
#    def print_forward(self):
#       if self.head is None:
#          print("List is empty.")
#          return
#       current=self.head
#       print("\n---FORWARD TRAVERSAL---")
#       while True:
#          print(current.data, end=" ")
#          current=current.next
#          if current==self.head:
#             break
#    def print_backward(self):
#       if self.head is None:
#          print("List ise empty.")
#          return
#       current=self.head.prev
#       print("\n---BACKWARD TRAVERSAL---")
#       while True:
#          print(current.data, end =" ")
#          current=current.prev
#          if current==self.head.prev:
#             break
# dll=DLL()
# dll.insert_values(["v", "a", "n", "i"])
# print("\nInitial list: ")
# dll.display()
# print("\nAfter inserting s after i : ")
# dll.insert_after_value("i", "s")
# dll.display()
# print("\nAfter removing s: ")
# dll.remove_by_value("s")
# dll.display()
# print("\nAfter trying to remove h: ")
# dll.remove_by_value("h")
# dll.display()
# dll.print_forward()
# dll.print_backward()

# #Basic operations of deque using circular array
# max= 5
# queue=[]
# front = -1
# rear = -1
# def insert_front(item):
#    global front, rear
#    if (rear + 1) % max == front:
#       print("OverFlow!!")
#    elif front==-1:
#       front=rear=0
#       queue[front]=item
#    else:
#       front=(front - 1 + max) %max
#       queue[front]=item     
            
# def insert_rear(item):
#    global front, rear
#    if (rear + 1) % max == front:
#       print("OverFlow!!")
#    elif front==-1:
#       front=rear=0
#       queue[rear]=item
#    else:
#       rear=(rear+1) %max
#       queue[rear]=item    

# def delete_front():
#    global front, rear 
#    if front==-1:
#       print("UnderFlow!!")
#    else:
#       item=queue[front]
#       if front==rear:
#          front=rear=-1
#       else:
#          front=(front+1)%max
#       print("Deleted item: ", item)      

# def delete_rear():
#    global front, rear 
#    if front==-1:
#       print("UnderFlow!!")
#    else:
#       item=queue[rear]
#       if front==rear:
#          front=rear=-1
#       else:
#          rear=(rear-1+max)%max
#       print("Deleted item: ", item) 

# def display():
#    if front==-1:
#       print("Deque is empty")
#    else:
#       i=front
#       while True:
#          print(queue[i], end=" ")
#          if i==rear:
#             break
#          i=(i+1)%max
#       print()                  

#construct full binary tree and do basic operations
# import random
# class Node:
#    def __init__(self,data):
#       self.data=data
#       self.left=None
#       self.right=None
# class FullBinaryTree:
#    def __init__(self):
#       self.root=None
#    def find_min(self,node):
#       if node is None:
#          return float('inf')
#       left_min=self.find_min(node.left)
#       right_min=self.find_min(node.right)
#       return min(node.data, left_min, right_min)
#    def find_max(self,node):
#       if node is None:
#          return float('-inf')
#       left_max=self.find_max(node.left)
#       right_max=self.find_max(node.right)
#       return max(node.data, left_max, right_max)
#    def calculate_sum(self,node):
#       if node is None:
#          return 0
#       return (node.data + self.calculate_sum(node.left) + self.calculate_sum(node.right))
#    def pre_order_traversal(self,node):
#       if node is not None:
#          print(node.data, end=" ")
#          self.pre_order_traversal(node.left)
#          self.pre_order_traversal(node.right)
#    def post_order_traversal(self,node):
#       if node is not None:
#          self.post_order_traversal(node.left)
#          self.post_order_traversal(node.right)
#          print(node.data, end=" ")
#    def in_order(self,node):
#       if node is not None:
#          self.in_order(node.left)
#          print(node.data, end=" ")
#          self.in_order(node.right)
# tree=FullBinaryTree()
# values=random.sample(range(1,101), 10)
# nodes=[Node(value) for value in values]  
# for i in range(len(nodes)):
#    left_index=2*i+1
#    right_index=2*i+2
#    if left_index < len(nodes):
#       nodes[i].left=nodes[left_index]   
#    if right_index < len(nodes):
#       nodes[i].right= nodes[right_index] 
# tree.root=nodes[0]
# print("Values inserted are: ", values)
# print("Minimum value: ", tree.find_min(tree.root))
# print("Maximum value: ", tree.find_max(tree.root))
# print("sum of all nodes value: ", tree.calculate_sum(tree.root))
# print("\n---Preorder traversal---")   
# tree.pre_order_traversal(tree.root)          
# print("\n---postOrder traversal---")
# tree.post_order_traversal(tree.root)
# print("\n---inOrder traversal---")
# tree.in_order(tree.root)

#Binary search tree basic operations
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.left=None
#         self.right=None
# class BST:
#     def __init__(self):
#         self.root=None
#     def insert(self,root,data):
#         if root is None: 
#             return Node(data)
#         if data < root.data :
#             root.left=self.insert(root.left, data)
#         elif data > root.data:
#             root.right=self.insert(root.right, data)
#         return root 
#     def search(self,root,data):
#         if root is None:
#             return False
#         if data < root.data:
#             return self.search(root.left, data)
#         return self.search(root.right, data)
#     def find_min(self,root):
#         current=root
#         while current and current.left:
#             current=current.left
#         return current 
#     def delete(self,root,data):
#         if root is None:
#             return None
#         if data < root.data:
#             root.left= self.delete(root.left, data)
#         elif data > root.data:
#             root.right= self.delete(root.right, data)
#         else:
#             if root.left is None:
#                 return root.right
#             elif root.right is None:
#                 return root.left
#             temp = self.find_min(root.right)
#             root.data=temp.data
#             root.right=self.delete(root.right, temp.data)
#         return root
#     def height(self,root):  
#         if root is None:
#             return 0
#         return 1 + max(self.height(root.left), self.height(root.right)) 
#     def is_balanced(self,root):
#         def check_height(node):
#             if node is None:
#                 return 0
#             left_height=check_height(node.left)
#             if left_height==-1:
#                 return -1
#             right_height=check_height(node.right)
#             if right_height==-1:
#                 return -1
#             if abs(left_height-right_height)==-1:
#                 return -1
#             return check_height(root) != -1
#     def inorder(self,root):
#         if root:
#             self.inorder(root.left)
#             print(root.data, end=" ")
#             self.inorder(root.right)    
# tree=BST()
# root=None
# values=[12,35,14,97,36,65,89]
# for value in values:
#     root=tree.insert(root, value)
# print("Initial BST values: ", values) 
# new_value=39
# root=tree.insert(root, new_value)
# print("After inserting : ", new_value)
# tree.inorder(root)   
# print("\nHeight of the tree: ", tree.height(root))   
# delete_value=35
# root=tree.delete(root, delete_value)
# print("\nAfter deleting value: ", delete_value)
# tree.inorder(root)
# if tree.is_balanced(root):
#     print("\nBST is balanced")
# else:
#     print("\nBST is not balanced")
# search_value=60
# if tree.search(root, search_value):
#     print(search_value, ":found in the BST")
# else:
#     print(search_value, ":not found in the BST")                
                
#Heap construction
# import heapq
# class Heap:
#     def __init__(self):
#         self.heap=[] 
#     def insert(self,value):
#         heapq.heappush(self.heap, -value)       
#     def find_max(self):
#         if self.heap:
#             return -self.heap[0]
#         return None   
#     def delete_max(self):
#         if self.heap:
#             return -heapq.heappop(self.heap)
#         return None
#     def build_heap(self,elements):
#         for element in elements:
#             self.insert(element)    
#     def display(self):
#         return [-x for x in self.heap] 
# elements=[2,4,6,8,10,12,14,16,18,20]    
# max_heap=Heap()     
# max_heap.build_heap(elements)
# print("Initial max heap: ", max_heap.display())
# rollNumSum=12
# max_heap.insert(rollNumSum)
# print("After inserting: ", rollNumSum, " Max heap is: ", max_heap.display())
# max_element=max_heap.find_max()
# print("\nMax element in the Max heap: ", max_element)
# first_deleted=max_heap.delete_max()
# print("\nAfter deleting 1st max element, the heap is: ", max_heap.display())
# second_deleted=max_heap.delete_max()
# print("\nAfter deleting 2nd max element, the heap is: ", max_heap.display())

#Array operations simple program
# array=[]
# n=int(input("Enter number of elements ou want store in array: "))
# for i in range(n):
#     userInput=int(input(f"enter element {i+1} :"))
#     array.append(userInput)
# print("Initial array elements : ", array)
# n1=int(input("Enter the number you want insert: "))
# index=int(input(f"Enter index to insert {n1} element: "))
# array.insert(index, n1)
# print(f"\nAfter inserting {n1} at {index} index...")
# print("Array elements are : ", array)
# n2=int(input("\nEnter the position which you want to delete the value: "))
# del array[n2]
# print("\nAfter deleting elment from specifed position: ")
# print("Array elements are: ", array)

# key=int(input("Enter key to search in array : "))
# for i in array:
#     if i==key:
#         print("Key found!!")
#         break
#     print("key not found")
   
# print(max(array), "->largest element")
# print(min(array), "->Smallest element")
# array.remove(max(array))
# second_largest=max(array)            
# print("Second largest element: ", second_largest)        
                      
#selection sort(asscending order)
# def selectionSort(arr):
#     n=len(arr)
#     for i in range(n-1):
#         min_index=i
#         for j in range(i+1, n):
#             if arr[j]< arr[min_index]:
#                 min_index=j
#         arr[i], arr[min_index]=arr[min_index], arr[i]         
#     return arr
# arr=[5, 7, 8, 1, 9, 0 ]
# print("Original array:", arr)    
# print("Sorted array: ", selectionSort(arr)) 

#selection sort(descending order)
# def selectionSort(arr):
#     n=len(arr)
#     for i in range(n-1):
#         max_index=i
#         for j in range(i+1, n):
#             if arr[j]>arr[max_index]:
#                 max_index=j
#         arr[i], arr[max_index] = arr[max_index], arr[i]     
#     return arr
# arr=[3, 5, 1, 0, 9, 26, 20, 24, 100, 99, 88]
# print("Original array: ", arr)
# print("Sorted array: ", selectionSort(arr))       


#quick sort 1st position as pivot
# def quickSort(array):
#     if len(array) <=1:
#         return array
#     pivot=array[0]
#     left=[]
#     right=[]
#     for i in array[1:]:
#         if i < pivot:
#             left.append(i)
#         else:
#             right.append(i)
#     return quickSort(left) + [pivot] + quickSort(right)
# array=[55, 45, 30, 25, 26, 12, 32, 1, 0]
# print("Original array: ", array)
# print("Sorted array: ", quickSort(array))            

#quick sort any position as pivot
# def quickSort(arr, pivot_index):
#     if len(arr)<=1:
#         return arr
#     pivot=arr[pivot_index]
#     left=[]
#     right=[]
#     for i in range(len(arr)):
#         if i==pivot_index:
#             continue
#         if arr[i]< pivot:
#             left.append(arr[i])
#         else:
#             right.append(arr[i])    
#     return quickSort(left, len(left)//2) + [pivot] + quickSort(right, len(right)//2)
# arr=[77, 23, 12, 25, 70, 15, 63]
# pivot_index=int(input("enter index number you want to take it as pivot: "))
# print("original array: ",arr)
# print("sorted array: ", quickSort(arr, pivot_index))

#Music Playlist Management 🎵
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# class LinkedList():
#     def __init__(self):
#         self.head=None
#     def insert_new_song_atEnd(self,data):
#         newNode=Node(data)
#         if self.head is None:
#             self.head=newNode
#             newNode.next=None
#         else:
#             current=self.head
#             while current.next !=None:
#                 current=current.next
#             current.next=newNode
#     def insert_new_song_atPosition(self, data, position):
#         newNode = Node(data)

#         if position == 1:
#           newNode.next = self.head
#           self.head = newNode
#         else:
#           current = self.head

#           for i in range(position - 2):
#              current = current.next

#           newNode.next = current.next
#           current.next = newNode
#     def delete_song_byName(self, song):
#         if self.head==None:
#             print("Song list is empty!!")
#             return
#         if self.head.data==song:
#             self.head=self.head.next
#             print("Song deleted")
#             return
#         current=self.head
#         while current.next !=None:
#             if current.next.data==song:
#                 current.next=current.next.next
#                 print("song deleted!!")
#                 return
#             current=current.next
#         print("song not found!!") 
#     def search_by_songName(self,song):
#         if self.head is None:
#             print("song list is empty!!")
#             return
#         current=self.head
#         while current is not None:
#             if current.data==song:
#                 print(song, "->song found!!")
#                 return
#             current=current.next
#         print("song not found!!")    
    
#     def display_playlist(self):
#         if self.head is None:
#            print("Playlist is empty!!")
#            return

#         current = self.head

#         while current is not None:
#            print(current.data, end=" -> ")
#            current = current.next

#         print("None")
#     def count_songs(self):
#          count = 0
#          current = self.head

#          while current is not None:
#              count += 1
#              current = current.next

#          print("Total songs:", count)
    
#     def reverse_playlist(self):                            
#          prev = None
#          current = self.head

#          while current is not None:
#               nextNode = current.next
#               current.next = prev
#               prev = current
#               current = nextNode

#          self.head = prev
#          print("Playlist reversed successfully!")
#          self.display_playlist()
# #- nextNode saves the remaining linked list.
# #- current.next = prev reverses the link.
# #- prev = current moves the previous pointer.
# #- current = nextNode moves to the next node.
# #- self.head = prev updates the head.    
# ll=LinkedList()
# ll.insert_new_song_atEnd("Biggest hits & pops")
# ll.insert_new_song_atEnd("All-Time favorites")
# ll.insert_new_song_atEnd("chill & healing vibes")
# ll.display_playlist()
# ll.insert_new_song_atPosition("Genre & activity mixes", 3)
# ll.display_playlist()
# ll.search_by_songName("you're the night")
# ll.count_songs()
# ll.reverse_playlist()

#Browser History Management
class Stack:
    def __init__(self):
        self.stack=[]
        self.top=-1
    def push(self,webpage):
        self.stack.append(webpage)
        self.top+=1
        print(webpage, "->pushed to stack sucessfully..")
    
    def pop(self):
         if self.top == -1:
            print("Browser history is empty!")
         else:
            removed = self.stack.pop()
            self.top -= 1
            print(removed, "removed from browser history!")
    def peek(self):
        if self.top==-1:
            print("stack is empty!!")
        else:
            print("Top element: ", self.stack[self.top])    
    def display(self):
         if self.top == -1:
              print("Stack is empty!")
         else:
              print("Browser History (TOP to BOTTOM):")
 
              for i in range(self.top, -1, -1):
                    print(self.stack[i])
    def isEmpty(self):
        if self.top==-1:
            print("stack is empty!!")
            return True
        else:
            print("Stack is not empty!!")
            return False
    def size(self):
        # print("The size of stack is:", len(self.stack))
        print("The size of stack is:", self.top + 1)
    
       
s=Stack()
s.push("Github")
s.push("Youtube")
s.push("Google")
s.push("Instagram")
s.push("WhatsApp") 
s.pop()                    
print("Stack:", s.stack)
print("Top:", s.top)
s.peek()           
s.display()
s.isEmpty()
s.pop()
s.pop()
# s.pop()
# s.pop()
s.isEmpty()
print("Stack:", s.stack)
s.size()