class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

n1 = Nodo (91)
n2 = Nodo (69)
n3 = Nodo (74)

n1.siguiente = n2
n2.siguiente = n3

actual = n1
i = 1 
while actual is not None: 

    print("Nodo:", i,"|", "Direccion:", hex(id(actual)),"|", "dato:", actual.dato,"|" )

    actual = actual.siguiente
    i        = i + 1 

def insertar_inicio(self, dato):
    nuevo = Nodo(dato)
    nuevo.siguiente = self.head 
    self.head = nuevo
    self.size += 1

class Linked_list:
    def __init__(self):
        self.head = None
        self.tall = None
        self.size = 0
        
    def insert_first(self, dato):
        new_node = Node(dato)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def show_list(self):
        print(f"Head = {self.head} --- tail = {self.tail} --- Size = {self.size} ")
        print("Nodes: ")
        current = self.head
        while current is not None:
            print(f"data = {current.data} ---> next = {current.next}")

new_list = Linked_list()
print(new_list.head)
new_list.insert_first(42)