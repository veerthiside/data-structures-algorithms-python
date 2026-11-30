# linked list implementation

# try linked list inserting at the start code 

# steps:
# 1. create a Node class
# 2. create a LinkedList class
# 3. inside the 'LinkedList' class, create methods for inserting at the beginning and print 


# class Node:
#     def __init__(self, data=None, next=None):
#         self.data = data
#         self.next = next

# class LinkedList:
#     def __init__(self):
#         self.head = None

#     def insert_at_beginning(self, data): # DOUBT DIDN'T UNDERSTOOD THIS PART COMPLETELY
#         node = Node(data, self.head) # ⭐ yaha pe exactly kya ho raha hai. lag yesa raha hai ki ham ek object create kar rahe hai using 'Node' class.
#         self.head = node # ⭐ yaha pe exactly kya ho raha hai. lag yesa raha hai ki ham self.head ka value 'node' object se le rahe hai.
        

#     def print(self):
#         if self.head is None:
#             print('Linked list is empty.')

#         itr = self.head
#         llstr = ''

#         while itr:
#             llstr += str(itr.data) + '→'
#             itr = itr.next
#         print(llstr)

#     def insert_at_end(self, data): # DOUBT DIDN'T UNDERSTOOD THIS PART COMPLETELY
#         if self.head is None:
#             self.head = Node(data, None)
#             return

#         # if self.head isn't empty - ⭐ DOUBT how is this case possible? since the address part of last element will always be empty i.e. null
#         itr = self.head

#         while itr.next:
#             itr = itr.next

#         itr.next = Node(data, None)

#     def insert_values(self, data_list):
#         self.head = None
#         for data in data_list:
#             self.insert_at_end(data)

#     def get_length(self):
#         count = 0
#         itr = self.head
#         while itr:
#             count += 1
#             itr = itr.next

#         return count

#     def remove_at(self, index):
#         if index < 0 or index >= self.get_length():
#             raise Exception("Invalid index.")

#         if index == 0:
#             self.head = self.head.next
#             return
#         # here garbage collection automatically happens

#         count = 0
#         itr = self.head
#         while itr:
#             if count == index - 1: # index - 1 coz whatever we are doing we are doing on the previou node
#                 itr.next = itr.next.next
#                 break

#             itr = itr.next
#             count += 1

#     def insert_at(self, index, data):
#         if index < 0 or index >= self.get_length():
#             raise Exception("Invalid index.")

#         if index == 0:
#             self.insert_at_beginning(data)
#             return

#         count = 0
#         itr = self.head
#         while itr:
#             if count == index - 1:
#                 node = Node(data, itr.next)
#                 itr.next = node
#                 break
            
#             itr = itr.next
#             count += 1

# if __name__ == '__main__':
#     ll = LinkedList()
#     ll.insert_at_beginning(5)
#     ll.insert_at_beginning(4)
#     ll.insert_at_beginning(3)
#     ll.insert_at_beginning(2)
#     ll.insert_at_beginning(1)
#     ll.insert_at_end(10)
#     ll.insert_at_end(20)
#     ll.insert_at_end(30)
#     ll.insert_at_end(40)
#     ll.insert_at_end(50)
#     ll.print()
#     print()
#     ll.insert_values(['banana', 'mango', 'grapes', 'orange'])
#     ll.print()
#     print()
#     length = ll.get_length()
#     print(f"Length of the Linked List: {length}.")
#     print()
#     ll.remove_at(2)
#     ll.print()
#     # ll.remove_at(20)
#     ll.insert_at(0, "figs")
#     ll.insert_at(1, "guava")
#     ll.print()



# redo
# 1. insert_at_beginning ✅
# 2. insert_at_end ✅
# 3. insert_values ✅
# 4. get_length ✅
# 5. remove_at ✅
# 6. insert_at ✅
    
class Node:
    def __init__(self, data, next=None): # __init__ is a constructor (a special method). when an object is created, python runs the following instructions automatically or technically it initialises the object or builds the object. 
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None # self.head is a pointer pointing to None

    def insert_at_beginning(self, data): # self tells the method, on which object it is working on. so ll.insert_at_beginning(1) converts to LinkedList.insert_at_beginning(ll, 1)      
        node = Node(data, self.head) 
        self.head = node # self.head points towards this newly created 'node'

    def print(self):
        if self.head is None:
            print("LinkedList is empty!")
            return

        current_node = self.head
        llstr = ''

        while current_node:
            llstr = llstr + str(current_node.data) + '→'
            current_node = current_node.next
        print(llstr)

    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data, None)
            return

        current_node = self.head
        while current_node.next:
            current_node = current_node.next

        current_node.next = Node(data, None)

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    def get_length(self):
        count = 0
        current_node = self.head # here we create another variable that is pointing where self.head is pointing. both current_node and self.head points to the same thing.
        while current_node:
            current_node = current_node.next
            count += 1

        return count

    def remove_at(self, index):

        if index < 0 or index >= self.get_length():
            raise IndexError('Invalid index!')

        if index == 0:
            self.head = self.head.next
            return

        count = 0
        current_node = self.head

        while current_node:
            if count == index - 1:
                current_node.next = current_node.next.next # current_node.next is a pointer
                break

            count += 1
            current_node = current_node.next

    def insert_at(self, index, data):
        if index < 0 or index > self.get_length():
            raise IndexError('Invalid index!')

        if index == 0:
            self.insert_at_beginning(data)
            return

        count = 0
        current_node = self.head
        while current_node:
            if count == index - 1:
                node = Node(data, current_node.next) # new node first points to the old next node, then current_node.next points to the new node
                current_node.next = node
                break
            current_node = current_node.next
            count += 1



if __name__ == '__main__':
    # ll = LinkedList()
    # ll.insert_at_beginning(3)
    # ll.insert_at_beginning(2)
    # ll.insert_at_beginning(1)
    # ll.print()

    # ll.insert_at_end(1)
    # ll.insert_at_end(2)
    # ll.insert_at_end(3)
    # ll.print()

    # fruits = ['mango', 'guava', 'figs', 'pineapple']
    # ll.insert_values(fruits)
    # ll.print()
    # print(f"Total length of linked list is {ll.get_length()}.")
    # ll.remove_at(1)
    # ll.print()
    # ll.insert_at(2, 'banana')
    # ll.print()
    # ll.insert_at(0, 'kiwi')
    # ll.print()
    # ll.insert_at(1, 'jackfruit')
    # ll.print()
    # ll.insert_at(6, 'tomato')
    # ll.print()
    # ll.remove_at(6)
    # ll.print()
    # additional test cases
    ll = LinkedList()
    ll.insert_at(0, 'kiwi')
    ll.print()          
    ll.remove_at(0)
    ll.print()          # LinkedList is empty!   (once, no blank line)
    try:
        ll.insert_at(5, 'x')
    except IndexError as e:
        print(e)       

