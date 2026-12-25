
"""
Linked List in Python
Insertion, Deletion and Display
"""

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insertion at end
    def insertion(self, data):
        newNode = Node(data)

        if self.head is None:
            self.head = newNode
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = newNode

    # Deletion by value
    def deletion(self, value):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        temp = self.head

        while temp.next is not None:
            if temp.next.data == value:
                temp.next = temp.next.next
                return

            temp = temp.next

        print("Value not found")

    # Display linked list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main program
l1 = LinkedList()

l1.insertion(10)
l1.insertion(20)
l1.insertion(30)

print("Linked List:")
l1.display()

print("After Deletion:")
l1.deletion(20)
l1.display()
