# Nodo es una clase separada para que ListaEnlazada no dependa de tipos específicos.
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

# Estructura lineal dinámica donde cada nodo se enlaza al siguiente mediante referencia.
class ListaEnlazada:
    def __init__(self):
        self.cabeza = None  
        self.tamanio = 0    

    # Antes de insertar se verifica si ya existe, para no tener datos repetidos.
    def insertar_sin_repetir(self, dato):
        if self.contiene(dato):
            return

        # Crea un nuevo nodo y lo enlaza al inicio de la lista.
        nuevo = Nodo(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo
        self.tamanio += 1


    # Recorre la lista nodo por nodo buscando el dato.
    # Retorna True si lo encuentra, False si llega al final sin encontrarlo.
    def contiene(self, dato):
        actual = self.cabeza

        while actual is not None:
            if actual.dato == dato:
                return True
            actual = actual.siguiente

        return False


    # Se usa para visualizar el estado de la lista al momento de hacer pruebas.
    def mostrar(self):
        actual = self.cabeza

        while actual is not None:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente

        print("NULL")


    # Retorna True si la lista no tiene ningún nodo.
    def esta_vacia(self):
        return self.cabeza is None
