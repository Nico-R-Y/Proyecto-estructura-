from estructuras.lista_enlazada import ListaEnlazada


class Usuario:
    def __init__(self, user_id, seguidores, cantidad_amigos, estados):
        self.user_id         = user_id
        self.seguidores      = seguidores
        self.cantidad_amigos = cantidad_amigos
        self.estados         = estados
        # El dataset no registra contactos directamente, se infieren por hashtags compartidos.
        self.contactos_simulados = ListaEnlazada()

    # Se excluye al propio usuario para no generar una auto-relación sin sentido.
    def agregar_contacto(self, user_id_contacto):
        if self.user_id != user_id_contacto:
            self.contactos_simulados.insertar_sin_repetir(user_id_contacto)

    # Formato resumido para mostrar el usuario en consola durante la demo.
    def __str__(self):
        return (f"Usuario {self.user_id} | "
                f"Seguidores: {self.seguidores} | "
                f"Amigos: {self.cantidad_amigos} | "
                f"Contactos simulados: {self.contactos_simulados.tamanio}")
