from estructuras.lista_enlazada import ListaEnlazada


class Post:
    def __init__(self, post_id, user_id, fecha, texto, favoritos, retuits):
        self.post_id   = post_id
        self.user_id   = user_id
        self.fecha     = fecha
        self.texto     = texto
        self.favoritos = favoritos
        self.retuits   = retuits
        # El dataset no registra likes directamente, se infieren por hashtags compartidos.
        self.likes_simulados = ListaEnlazada()

    # Se excluye al autor porque likear tu propio post no es una interacción real.
    def agregar_like(self, user_id):
        if user_id != self.user_id:
            self.likes_simulados.insertar_sin_repetir(user_id)

    # Formato resumido para mostrar el post en consola durante la demo.
    def __str__(self):
        return (f"Post {self.post_id} | "
                f"Usuario {self.user_id} | "
                f"Favoritos: {self.favoritos} | "
                f"Retuits: {self.retuits} | "
                f"Likes simulados: {self.likes_simulados.tamanio}\n"
                f"Texto: {self.texto}")
