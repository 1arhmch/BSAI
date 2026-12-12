
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def add_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")


dll = DoublyLinkedList()

# First create a list
n = int(input("Enter number of nodes: "))
for i in range(n):
    num = int(input("Enter number: "))
    dll.add_at_end(num)

print("\nOriginal List:")
dll.display()

# Ask user for new number
new_num = int(input("\nEnter number to add at end: "))

dll.add_at_end(new_num)

print("\nUpdated List:")
dll.display()



class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def add_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def add_at_position(self, data, position):
        if position < 1:
            print("Invalid Position")
            return

        new_node = Node(data)

        if position == 1:
            new_node.next = self.head

            if self.head:
                self.head.prev = new_node

            self.head = new_node
            return

        temp = self.head
        count = 1

        while temp and count < position - 1:
            temp = temp.next
            count += 1

        if temp is None:
            print("Position Out of Range")
            return

        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

        temp.next = new_node

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")


dll = DoublyLinkedList()

# First create a list
n = int(input("Enter number of nodes: "))

for i in range(n):
    num = int(input("Enter number: "))
    dll.add_at_end(num)

print("\nOriginal List:")
dll.display()

# Ask user for new number and position
new_num = int(input("\nEnter number to add: "))
position = int(input("Enter position: "))

dll.add_at_position(new_num, position)

print("\nUpdated List:")
dll.display()
