class Cancion:
    def __init__(self, titulo, artista, ano, genero ):
        self.titulo = titulo
        self.artista = artista
        self.ano = ano
        self.genero = genero

    def show(self):
        print(f"titulo = {self.titulo}")      
        print(f"artista = {self.artista}") 
        print(f"ano = {self.ano}")
        print(f"genero = {self.genero}")  


class Linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def insert_first(self, titulo, artista, ano, genero):
        new_Cancion = Cancion(titulo, artista, ano, genero)
        if (self.head == None):
            self.head = new_Cancion
            self.tail = new_Cancion
        else:
            new_Cancion.next = self.head
            self.head = new_Cancion
        self.size += 1

    def insert_last(self, titulo, artista, ano ,genero):
        new_Cancion= Cancion(titulo, artista, ano, genero)
        if (self.head == None):
            self.head = new_Cancion
            self.tail = new_Cancion
        else:
            self.tail.next = new_Cancion
            self.tail = new_Cancion
        self.size += 1


    def show_list(self):
        print("\n==========================================")
        print("          LISTA DE REPRODUCCION")
        print("==========================================")
        
        current = self.head
        position  = 1
        
        while current is not None:
            print(f"\nCancion #{position}")
            print(f"Titulo : {current.titulo}")
            print(f"Artista: {current.artista}")
            print(f"Año    : {current.año}")
            print(f"Genero : {current.genero}")
            
            current = current.next
            position += 1
            
            print("\n==========================================")
        print(f"Total de canciones: {self.size}")
        print("==========================================")
        
        
new_list = Linked_list()

new_list.insert_last(
    "Blinding Lights",
    "The Weeknd",
    "2020",
    "Pop"
)

new_list.insert_last(
    "Caile",
    "Luar La L",
    "2020",
    "trap"
)

new_list.insert_last(
    "contigo na mas",
    "Luar La L",
    "2026",
    "trap"
    
)

new_list.insert_last(
    "Billie jean",
    "Michale Jackson",
    "1983",
    "Pop"
)

new_list.insert_last(
    "Ganas de ti",
    "Arcangel",
    "2008",
    "Reguetton"
)

while True:
    print("\n========Menu=========")
    print("1: inserta cancion")
    print("2: Buscar cancion")
    print("3: Mostrar cancion")
    print("4 salir")
    
    opcion = input ("Selecione una opcion:")
    
    if opcion == "1" :
        print("Insertar cancion")
        Titulo = input("Inserte el Titulo de la cancion: ")
        artsta = input("Inserte el nombre del artista:")
        ano = input("Inserte el año de la cancion:")
        genero = input("Inserte el genero de la cancion:")
        new_list.insert_first((Titulo, artsta, ano, genero))
    elif opcion == "2" :
        print("Buscar cancion")
    elif opcion == "3" :
        print("Mostrar cancion")
    elif opcion == "4" :
        print("Salir")
        break
    else:
        print("opcion no valida")