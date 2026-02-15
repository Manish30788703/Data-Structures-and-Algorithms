#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Doubly Linked List

# 1. Define a class Node to describe a node o f a doubly linked list.
# 2. Define a class DLL to implement Doubly Linked List with _init_() method to create and initialise start reference variable.
# 3. Define a method is_empty() to check if the linked list is empty in DLL class.
# 4. In class DLL, define a method insert_at_start() to insert an element at the starting of the list.
# 5. In class DLL, define a method insert_at_last() to insert an element at the end of the list.
# 6. I n class DLL, define a method search() to find the node with specified element value.
# 7. I n class DLL, define a method insert_after() to insert a new node after a given node of the list.
# 8. In class DLL, define a method to print all the elements of the list.
# 9. I n class DLL, implement iterator for DLL to access all the elements of the list in a sequence.
# 10. I n class DLL, define a method delete_first() to delete first element from the list.
# 11. I n class DLL, define a method delete_last() to delete last element from the list.
# 12. In class DLL, define a method delete_item() to delete specified element from the list


# In[5]:


class Node:
    def __init__(self,item = None, prev = None, next = None):
        self.prev = prev
        self.item = item
        self.next = next

class DLL:
    def __init__(self,start=None):
        self.start = start

    def is_empty(self):
        return self.start==None

    def insert_at_first(self,data):
        n = Node(data,None,self.start)
        if not self.is_empty():
            self.start.prev = n
        self.start = n

    def insert_at_last(self,data): 
        n = Node(data)
        if self.start is None:
            self.start = n
            return
        temp = self.start
        while temp.next is not None:
            temp = temp.next
        temp.next = n
        n.prev = temp
    def search(self,data):
        temp = self.start
        while temp != None:
            if temp.item == data:
                return temp
            temp = temp.next
        return None

    def insert_after(self,temp,data):
         if temp is not None:
             n = Node(data,temp,temp.next)
             if temp.next != None:
                 temp.next.prev = n 
             temp.next = n  

    def delete_first(self):
        temp = self.start
        if not self.is_empty():
            self.start = temp.next
            if not self.is_empty():
                self.start.prev = None

    def delete_last(self):
        temp= self.start
        if temp is None:
            pass
        elif temp.next is None:
            self.start = None  # temp = None will not work because value is updating in temp, not in self.start
        elif temp.next is not None:
            while temp.next != None:
                temp = temp.next
            temp.prev.next=None #important line
    def delete_item(self,data):
        temp = self.start
        if self.is_empty():
            pass
        else:
            temp = self.start
            while temp is not None:
                if temp.item == data:
                    if temp.next is not None: 
                        temp.next.prev = temp.prev
                    if temp.prev is not None:
                        temp.prev.next = temp.next
                    else:
                        self.start = temp.next   # if first node is equal to data
                    break
                temp = temp.next  

    def print_all(self):
        temp = self.start
        while temp is not None:
            print(temp.item,end="<-->")
            temp = temp.next
    def __iter__(self):
        return DLLiterator(self.start)

class DLLiterator:
    def __init__(self,start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if not self.current: # self.current is None, not pointing to anyone then raise exception
            raise StopIteration
        data = self.current.item
        self.current = self.current.next
        return data

# dll1 = DLL()
# print(dll1.is_empty())
# dll1.insert_at_first(50)
# dll1.insert_at_first(40)
# dll1.insert_at_first(30)
# dll1.insert_at_first(20)
# dll1.insert_at_first(10)
# dll1.insert_at_last(60)
# dll1.insert_at_last(80)
# dll1.insert_after(dll1.search(60),70)
# dll1.delete_first()
# dll1.delete_last()
# dll1.delete_item(70)
# dll1.print_all()
# print()
# for i in dll1:
#     print(i)


# In[ ]:





# In[ ]:




