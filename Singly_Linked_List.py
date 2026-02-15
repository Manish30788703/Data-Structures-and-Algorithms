#!/usr/bin/env python
# coding: utf-8

# In[16]:


# Singly Linked List 

# 1. Define a class Node to describe a node of a singly linked list.
# 2. Define a class SLL to implement Singly Linked List with _init_() method to create and initialise start reference variable.
# 3. Define a method is_empty() to check if the linked list is empty in SLL class.
# 4. In class SLL, define a method insert_at_start() to insert an element at the starting of the list.
# 5. I n class SLL, define a method insert_at_last() to insert an element at the end of the
# 6. In class SLL, define a method search() to find the node with specified element value.
# 7. In class SLL, define a method insert_after() to insert a new node after a given node of the list.
# 8. In class SLL, define a method to print all the elements of the list.
# 9. In class SLL, implement iterator for SLL to access all the elements of the list in a sequence.
# 10. In class SLL, define a method delete_first() to delete first element from the list.
# 11. In class SLL, define a method delete_last() to delete last element from the list.
# 12. In class SLL, define a method delete_item() to delete specified element from the list


# In[8]:


get_ipython().system('jupyter nbconvert --to python Singly_Linked_List.ipynb')


# In[7]:


# create Node class
class Node:
    def __init__(self,item = None,next = None):
        self.item = item
        self.next = next
class ssl:
    def __init__(self,start = None):
        self.start = start

    def is_empty(self):
        return self.start==None

    def insert_at_start(self,data):
        n = Node(data) #create Node,  # item = data, next = self.start
        n.next = self.start
        self.start = n  # self.start refer to n 

    def insert_at_last(self,data):
        n = Node(data)  #create Node
        if not self.is_empty(): 
            temp = self.start #temp starting from self.start
            while temp.next is not None: #traversing on node
                temp = temp.next
            temp.next = n
        else:
            self.start = n #id llist is empty

    def search(self,data):
        temp = self.start
        while temp is not None:
            if temp.item == data:
                return temp
            temp = temp.next
        return None
    def insert_after(self,temp,data):
        if temp is not None:  # already search method is there so we can directly use that function for temp
            n = Node(data,temp.next)
            temp.next = n
    def print_all(self):
        temp = self.start
        while temp is not None:
            print(temp.item,end="-->")
            temp = temp.next
    def delete_first(self):
        if self.start is not None:
            self.start = self.start.next
    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next is None:
            self.start = None
        else:
            temp = self.start
            while temp.next.next is not None:
                temp = temp.next
            temp.next = None
    def delete_item(self,data):
        if self.start is None:
            pass
        elif self.start.next is None: # first element we have to delete
            if self.start.item == data:
                self.start = None
        else:                        # else will work when we have more that 2 values in list
            temp = self.start  
            if self.start == data:   # if we found value at first 
                self.start = temp.next
            else:
                while temp.next is not None:
                    if temp.next.item == data:
                        temp.next = temp.next.next
                        break
                    temp = temp.next

    def __iter__(self):  #iterator to access SLLiterator class 
        return SLLiterator(self.start) # return object of SLLiterator class and pass self.start

#iterator for loop
class SLLiterator:
    def __init__(self,start):
        self.current = start #this start is not a list start
    def __iter__(self):
        return self
    def __next__(self):
        if not self.current: # value is None
            raise StopIteration
        data = self.current.item
        self.current = self.current.next
        return data

# my_LList = ssl()
# print(my_LList.is_empty())
# my_LList.insert_at_start(20)
# my_LList.insert_at_start(10)
# my_LList.insert_at_last(30)
# my_LList.insert_after(my_LList.search(20),25)
# my_LList.print_all()
# my_LList.delete_first()
# print()
# my_LList.print_all()
# my_LList.insert_at_start(5)
# my_LList.delete_last()
# print()
# my_LList.insert_at_last(35)
# my_LList.print_all()
# my_LList.delete_item(25)
# my_LList.search(5)
# print()
# my_LList.print_all()
# print()
# for x in my_LList: # we made our list iterable using SSLiterable class 
#     print(x)


# In[ ]:





# In[ ]:




