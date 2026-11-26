""" class Node: # create a blueprint called node
    def __init__(self, data=None, next=None): # here are the instructions that you have to run automatically (attributes)
        self.data = data # remembers the value 'data' was given, and keeps it under the label data
        self.next = next # remembers the value 'next' was given, and keeps it under the label next

class LinkedList: # create a blueprint called LinkedList
    def __init__(self): # here are the instructions that you have to run automatically 
        self.head = None # attribute 'self.head'   

    def insert_at_beginning(self, data):
        node = Node(data, self.head)
        self.head = node # ⭐ to get the address of the already existing node do 'self.head = node'

    def print(self):
        if self.head is None:
            print("Linked list is empty.")
            return

        itr = self.head
        llstr = '' # llstr - linked list string

        while itr:
            llstr += str(itr.data) + "--->"
            itr = itr.next
        print(llstr)

if __name__ == '__main__':
    ll = LinkedList()
    ll.insert_at_beginning(5)
    ll.insert_at_beginning(2)
    ll.print() """


# try linked list inserting at the start code 

# steps:
# 1. create a Node class
# 2. create a LinkedList class
# 3. inside the 'LinkedList' class, create methods for inserting at the beginning and print 


class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data): # DOUBT DIDN'T UNDERSTOOD THIS PART COMPLETELY
        node = Node(data, self.head) # ⭐ yaha pe exactly kya ho raha hai. lag yesa raha hai ki ham ek object create kar rahe hai using 'Node' class.
        self.head = node # ⭐ yaha pe exactly kya ho raha hai. lag yesa raha hai ki ham self.head ka value 'node' object se le rahe hai.
        

    def print(self):
        if self.head is None:
            print('Linked list is empty.')

        itr = self.head
        llstr = ''

        while itr:
            llstr += str(itr.data) + '→'
            itr = itr.next
        print(llstr)

    def insert_at_end(self, data): # DOUBT DIDN'T UNDERSTOOD THIS PART COMPLETELY
        if self.head is None:
            self.head = Node(data, None)
            return

        # if self.head isn't empty - ⭐ DOUBT how is this case possible? since the address part of last element will always be empty i.e. null
        itr = self.head

        while itr.next:
            itr = itr.next

        itr.next = Node(data, None)

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            count += 1
            itr = itr.next

        return count

    def remove_at(self, index):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid index.")

        if index == 0:
            self.head = self.head.next
            return
        # here garbage collection automatically happens

        count = 0
        itr = self.head
        while itr:
            if count == index - 1: # index - 1 coz whatever we are doing we are doing on the previou node
                itr.next = itr.next.next
                break

            itr = itr.next
            count += 1

    def insert_at(self, index, data):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid index.")

        if index == 0:
            self.insert_at_beginning(data)
            return

        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                node = Node(data, itr.next)
                itr.next = node
                break
            
            itr = itr.next
            count += 1

if __name__ == '__main__':
    ll = LinkedList()
    ll.insert_at_beginning(5)
    ll.insert_at_beginning(4)
    ll.insert_at_beginning(3)
    ll.insert_at_beginning(2)
    ll.insert_at_beginning(1)
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)
    ll.insert_at_end(40)
    ll.insert_at_end(50)
    ll.print()
    print()
    ll.insert_values(['banana', 'mango', 'grapes', 'orange'])
    ll.print()
    print()
    length = ll.get_length()
    print(f"Length of the Linked List: {length}.")
    print()
    ll.remove_at(2)
    ll.print()
    # ll.remove_at(20)
    ll.insert_at(0, "figs")
    ll.insert_at(1, "guava")
    ll.print()
    
    