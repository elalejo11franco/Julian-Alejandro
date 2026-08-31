class Nodo:
    def __init__(self,dato):
        self.dato = dato
        self.siguiente = None
        
n1 =Nodo(56)
n2 =Nodo(47)
n3 =Nodo(20)

n1.siguiente = n2
n2.siguiente = n3

actual = n1
cont = 1
while actual is not None :
    print(f"None(cont) | Dato: {actual.dato} | |Direccion: {id(actual)} |")
    cont += 1
    actual=actual.siguiente
    
    


def insertar_inicio(self, dato):
    nuevo = Nodo(dato)
    nuevo.siguiente = self.head 
    self.head = nuevo
    self.size += 1

class Linked_list:
    def __init__(self, head, tail, size, dato):
        self.head = head
        self.tall = tail
        self.size = size
        self.dato = dato
        
    def insert_first(self, dato):
        nuevo = Nodo(dato) # Creo un objeto / Instanciar
        if self.head == None:
            self.head = nuevo
            self.tail = nuevo
        else:
            nuevo.siguiente = self.head # El nuevo nodo apunta al antiguo primer elemento
            self.head = nuevo # El nuevo nodo pasa a ser la cabeza de la lista
        self.size += 1 # Incrementamos el contador de tamano

    def insert_last(self, dato):
        nuevo = Nodo (dato)
        if self.head == None:
            self.head = nuevo
            self.tail = nuevo
        else:
            self.tail.siguiente = nuevo.siguiente # El antiguo tail apunta al nuevo tail
            self.tail = nuevo # Se cambia el tail por el nuevo
        self.zise +=1