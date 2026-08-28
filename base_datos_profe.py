class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def show(self):
        print(f"Data = {self.data}")      
        print(f"Next = {self.next}") 


class Linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def insert_first(self, data):
        new_node = Node(data)
        if (self.head == None):
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.size += 1

    def insert_last(self, data):
        new_node = Node(data)
        if (self.head == None):
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert_at(self, date, position):
        if (position == 0):
            self.insert_first(data)
        elif (position == self.size):
            self.insert_last(data)
        elif (position > self.size):
            print("The data can't be inserted")
        else:
            previous = self.head
            k = 0
            while k < position - 1:
                previous = previous.next
            new_node = None(data)
            new_none.next = new_node
            previous.next = new_node 


    def show_list(self):
        print(f"Head = {self.head} --- Tail = {self.tail} --- Size = {self.size}")
        print("Nodes: ")
        current = self.head
        while current is not None:
            print(f"data = {current.data} ---> next = {current.next}")
            current = current.next
 
new_list = Linked_list()
new_list.insert_first(42)
new_list.insert_last(10)
new_list.show_list()