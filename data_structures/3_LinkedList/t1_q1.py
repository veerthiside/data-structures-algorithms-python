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

    def insert_after_value(self, data_after, data_to_insert):
        # Search for first occurance of data_after value in linked list
        currentNode = self.head

        while currentNode:
            if currentNode.data == data_after:
                # Now insert data_to_insert after data_after node
                node = Node(data_to_insert, currentNode.next)
                currentNode.next = node
                return
            currentNode = currentNode.next

    def remove_by_value(self, data):
        # Remove first node that contains data
        count = 0
        currentNode = self.head

        while currentNode:
            if currentNode.data == data:
                self.remove_at(count)
                return
            currentNode = currentNode.next
            count += 1




        

if __name__ == '__main__':
    # ll = LinkedList()
    # ll.insert_values([1, 2, 1, 4, 5])
    # ll.print()
    # ll.insert_after_value(1, 10)
    # ll.print()
    # ll.insert_after_value(2, 20)
    # ll.print()
    # ll.insert_after_value(1, 30)
    # ll.print()
    # ll.insert_after_value(4, 40)
    # ll.print()
    # ll.insert_after_value(5, 50)
    # ll.print()
    # test cases:
    ll = LinkedList()
    ll.insert_values(["banana","mango","grapes","orange"])
    ll.print()
    ll.insert_after_value("mango","apple") # insert apple after mango
    ll.print()
    ll.remove_by_value("orange") # remove orange from linked list
    ll.print()
    ll.remove_by_value("figs")
    ll.print()
    ll.remove_by_value("banana")
    ll.remove_by_value("mango")
    ll.remove_by_value("apple")
    ll.remove_by_value("grapes")
    ll.print()

    # done, easy peasy lemon squeeze