# Doubly Linked List
# 1. insert_at_beginning ✅
# 2. insert_at_end ✅
# 3. insert_values ✅
# 4. get_length ✅
# 5. remove_at ✅
# 6. insert_at ✅
# 7. print_forward ✅
# 8. print_backward ✅

class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

class DoublyLinkedList:
    def __init__(self):
        self.head = None 

    def insert_at_beginning(self, data):  
        if self.head == None:
            node = Node(data, self.head, None) 
            self.head = node
        else:
            node = Node(data, self.head, None)
            self.head.prev = node
            self.head = node

    def get_last_node(self):
        currentNode = self.head

        while currentNode.next:
            currentNode = currentNode.next

        return currentNode

    def print_forward(self):
        if self.head is None:
            print("DoublyLinkedList is empty!")
            return

        current_node = self.head
        dllstr = ''

        while current_node:
            dllstr = dllstr + str(current_node.data) + '→'
            current_node = current_node.next
        print(dllstr)

    def print_backward(self):
        if self.head is None:
            print("DoublyLinkedList is empty!")
            return 

        lastNode = self.get_last_node()
        currentNode = lastNode
        dllstr = ''
        while currentNode:
            dllstr = dllstr + str(currentNode.data) + '→'
            currentNode = currentNode.prev
        print(f"DoublyLinkedList in reverse: {dllstr}")

    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data, None, None)
            return

        current_node = self.head
        while current_node.next:
            current_node = current_node.next

        current_node.next = Node(data, None, current_node)

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    def get_length(self):
        count = 0
        current_node = self.head 
        while current_node:
            current_node = current_node.next
            count += 1

        return count

    def remove_at(self, index):
        if index < 0 or index >= self.get_length():
            raise IndexError('Invalid index!')

        if index == 0:
            self.head = self.head.next
            self.head.prev = None
            return
            
        count = 0
        current_node = self.head

        while current_node:
            if count == index:
                current_node.prev.next = current_node.next
                if current_node.next:
                    current_node.next.prev = current_node.prev
                break

            count += 1
            current_node = current_node.next

    def insert_at(self, index, data):
        if index < 0 or index > self.get_length():
            raise IndexError('Invalid index!')

        if index == 0:
            self.insert_at_beginning(data)
            return

        if index == self.get_length():
            self.insert_at_end(data)
            return

        count = 0
        current_node = self.head
        while current_node:
            if count == index - 1:
                node = Node(data, current_node.next, current_node) # new node first points to the old next node, then current_node.next points to the new node
                current_node.next.prev = node
                current_node.next = node 
                break
            current_node = current_node.next
            count += 1

    # def insert_after_value(self, data_after, data_to_insert):
    #     # Search for first occurance of data_after value in linked list
    #     currentNode = self.head

    #     while currentNode:
    #         if currentNode.data == data_after:
    #             # Now insert data_to_insert after data_after node
    #             node = Node(data_to_insert, currentNode.next)
    #             currentNode.next = node
    #             return
    #         currentNode = currentNode.next

    # def remove_by_value(self, data):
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
    ll = DoublyLinkedList()
    print(1)
    ll.insert_values(["banana","mango","grapes","orange"])
    ll.print_forward()
    ll.print_backward()
    print(2)
    ll.insert_at_end("figs")
    ll.print_forward()
    print(3)
    ll.insert_at(0,"jackfruit")
    ll.print_forward()
    print(4)
    ll.insert_at(6,"dates")
    ll.print_forward()
    print(5)
    ll.insert_at(2,"kiwi")
    ll.print_forward()
    ll.insert_at(5,"pineapple")
    ll.print_forward()
    print(6)
    ll.remove_at(0)  
    ll.print_forward()
    print(7)
    ll.remove_at(1) 
    ll.print_forward()
    print(8)
    ll.remove_at(3)
    ll.print_forward()
    print(9)
    ll.remove_at(3)
    ll.print_forward()