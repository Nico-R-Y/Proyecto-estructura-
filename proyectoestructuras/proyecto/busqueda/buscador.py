from estructuras.lista_enlazada import ListaEnlazada
from procesamiento.stopwords import obtener_terminos, extraer_hashtags

# Se usa para buscar posts que contengan todos los términos a la vez.
def intersectar_listas(lista_a, lista_b):
    resultado = ListaEnlazada()

    # Parte desde el primer nodo de lista_a.
    actual = lista_a.cabeza

    while actual is not None:
        # Si el dato también está en lista_b, se agrega al resultado.
        if lista_b.contiene(actual.dato):
            resultado.insertar_sin_repetir(actual.dato)

        actual = actual.siguiente

    return resultado


# Clase encargada de buscar posts y contactos usando los índices invertidos.
class Buscador:

    # Guarda las estructuras que usará el buscador.
    def __init__(self, usuarios, posts, indice_posts, indice_usuarios, stopwords):
        self.usuarios        = usuarios
        self.posts           = posts
        self.indice_posts    = indice_posts
        self.indice_usuarios = indice_usuarios
        self.stopwords       = stopwords

    # Si se busca más de un término, se intersectan las listas para exigir que aparezcan todos.
    def buscar_posts_por_termino(self, consulta):
        terminos = obtener_terminos(consulta, self.stopwords)
        hashtags = extraer_hashtags(consulta)

        resultado = None
        hay_claves = False

        # Procesa los términos recorriendo la lista enlazada nodo por nodo.
        actual = terminos.cabeza

        while actual is not None:
            hay_claves = True

            lista_actual = self.indice_posts.obtener_lista(actual.dato)

            # Si un término no existe en el índice, no tiene sentido seguir buscando.
            if lista_actual is None:
                return ListaEnlazada()

            if resultado is None:
                resultado = lista_actual
            else:
                # Intersecta con los resultados anteriores para buscar coincidencias.
                resultado = intersectar_listas(resultado, lista_actual)

            if resultado.esta_vacia():
                return ListaEnlazada()

            actual = actual.siguiente

        actual = hashtags.cabeza

        while actual is not None:
            hay_claves = True

            lista_actual = self.indice_posts.obtener_lista(actual.dato)

            if lista_actual is None:
                return ListaEnlazada()

            if resultado is None:
                resultado = lista_actual
            else:
                resultado = intersectar_listas(resultado, lista_actual)

            if resultado.esta_vacia():
                return ListaEnlazada()

            actual = actual.siguiente

        if not hay_claves:
            print("  Consulta vacía o solo contiene stopwords.")
            return ListaEnlazada()

        return resultado

    # Busca los contactos simulados de un usuario en el índice de usuarios.
    def buscar_contactos_por_usuario(self, user_id):
        user_id = str(user_id)

        if user_id not in self.usuarios:
            print(f"  Usuario '{user_id}' no encontrado.")
            return ListaEnlazada()

        lista_contactos = self.indice_usuarios.obtener_lista(user_id)

        if lista_contactos is None:
            return ListaEnlazada()

        return lista_contactos

    # Solo muestra los primeros 5 para no saturar la consola en la demo.
    def mostrar_posts(self, lista_post_ids, limite=5):

        if lista_post_ids.esta_vacia():
            print("  No se encontraron publicaciones.")
            return

        total = lista_post_ids.tamanio
        print(f"  Se encontraron {total} publicación(es). Mostrando {min(limite, total)}:")
        print()

        
        actual = lista_post_ids.cabeza
        contador = 0

        while actual is not None and contador < limite:
            post_id = actual.dato

            if post_id in self.posts:
                post = self.posts[post_id]

                print(f"  ID:      {post.post_id}")
                print(f"  Usuario: {post.user_id}")
                print(f"  Texto:   {post.texto[:120]}")
                print(f"  Favs: {post.favoritos} | Retuits: {post.retuits} | "
                      f"Likes simulados: {post.likes_simulados.tamanio}")

                print("  Likes simulados:")

                
                actual_like = post.likes_simulados.cabeza
                contador_likes = 0

                while actual_like is not None and contador_likes < 3:
                    print(f"    - Usuario {actual_like.dato}")
                    actual_like = actual_like.siguiente
                    contador_likes += 1

                print("  " + "-" * 60)

            actual = actual.siguiente
            contador += 1

    # Muestra los contactos simulados de un usuario recorriendo su lista enlazada.
    def mostrar_contactos(self, user_id, lista_contactos):

        if lista_contactos.esta_vacia():
            print(f"  El usuario {user_id} no tiene contactos simulados.")
            return

        print(f"  Contactos simulados del usuario {user_id} ({lista_contactos.tamanio}):")
        print()

        actual = lista_contactos.cabeza

        while actual is not None:
            uid = actual.dato

            if uid in self.usuarios:
                u = self.usuarios[uid]
                print(f"  - Usuario {u.user_id} | "
                      f"Seguidores: {u.seguidores} | "
                      f"Amigos: {u.cantidad_amigos}")

            actual = actual.siguiente
