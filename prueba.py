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