from estructuras.lista_enlazada import ListaEnlazada


# Mapea claves (términos, usuarios, hashtags) a ListaEnlazada.
# Diccionario como mapa permitido por enunciado; valores son listas propias.
class IndiceInvertido:

    def __init__(self):
        self.indice = {} # Clave (str) -> ListaEnlazada 

    # Agrega un valor a la lista enlazada de la clave, creando la lista si no existe.
    def agregar(self, clave, valor):
        clave = str(clave).lower() # Minusculas para evitar duplicados por mayúsculas

        if clave not in self.indice:
            self.indice[clave] = ListaEnlazada() 

        self.indice[clave].insertar_sin_repetir(valor)


    # Retorna la lista enlazada asociada a una clave, o None si no existe.
    def obtener_lista(self, clave):
        clave = str(clave).lower()

        if clave in self.indice:
            return self.indice[clave]

        return None

    # Muestra las primeras entradas del índice para revisar su contenido.
    def mostrar(self, limite=10):
        for i, (clave, lista) in enumerate(self.indice.items()):
            if i >= limite:
                print(f"  ... ({len(self.indice) - limite} entradas más)")
                break

            print(f"  '{clave}': ", end="")
            lista.mostrar()
