import csv

from estructuras.post import Post
from estructuras.usuario import Usuario
from indices.indice_invertido import IndiceInvertido
from procesamiento.stopwords import cargar_stopwords, extraer_hashtags, obtener_terminos


# Lee el CSV y construye todas las estructuras del sistema.
# Retorna: usuarios, posts, indice_posts, indice_usuarios, stopwords.
# Los contactos y likes se generan de forma simulada usando hashtags compartidos,
# porque el dataset no tiene listas explícitas de amigos ni de usuarios que dieron like.
def cargar_dataset(ruta_csv, ruta_stopwords):
    stopwords               = cargar_stopwords(ruta_stopwords)
    usuarios                = {}
    posts                   = {}
    indice_posts            = IndiceInvertido()
    indice_usuarios         = IndiceInvertido()
    # Índice auxiliar: hashtag -> lista enlazada de usuarios que lo usaron.
    # Sirve para generar contactos y likes sin recorrer el dataset dos veces.
    indice_hashtag_usuarios = IndiceInvertido()

    print("Cargando dataset...")

    with open(ruta_csv, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f)

        for fila in lector:
            post_id = fila['post_id'].strip()
            user_id = fila['user_id'].strip()
            texto   = fila['post_text'].strip()
            fecha   = fila['post_created'].strip()
            favs    = int(fila['favourites']) if fila['favourites'].strip().isdigit() else 0
            retuits = int(fila['retweets'])   if fila['retweets'].strip().isdigit()   else 0

            # Si el post ya existe, se omite para evitar duplicidad.
            if post_id in posts:
                continue
            
            # Crea el post y lo guarda.
            post = Post(post_id, user_id, fecha, texto, favs, retuits)
            posts[post_id] = post

            # Si el usuario no existía, se crea y se guarda.
            if user_id not in usuarios:
                seguidores = int(fila['followers']) if fila['followers'].strip().isdigit() else 0
                amigos     = int(fila['friends'])   if fila['friends'].strip().isdigit()   else 0
                estados    = int(fila['statuses'])  if fila['statuses'].strip().isdigit()  else 0
                usuarios[user_id] = Usuario(user_id, seguidores, amigos, estados)

            # Recorre la lista enlazada de términos y los indexa apuntando al post_id.
            terminos = obtener_terminos(texto, stopwords)
            actual = terminos.cabeza

            while actual is not None:
                indice_posts.agregar(actual.dato, post_id)
                actual = actual.siguiente

            # Recorre la lista enlazada de hashtags, los indexa y registra el usuario.
            hashtags = extraer_hashtags(texto)
            actual = hashtags.cabeza

            while actual is not None:
                indice_posts.agregar(actual.dato, post_id)
                # Quita el # para usar el hashtag como clave sin símbolo.
                clave = actual.dato.lstrip('#')
                indice_hashtag_usuarios.agregar(clave, user_id)
                actual = actual.siguiente

    print("Generando contactos simulados...")

    for clave, lista_usuarios in indice_hashtag_usuarios.indice.items():

        actual_i = lista_usuarios.cabeza

        while actual_i is not None:
            # Segundo puntero: compara contra todos los demás usuarios del mismo hashtag.
            actual_j = lista_usuarios.cabeza

            while actual_j is not None:
                # Evita que un usuario se agregue a sí mismo como contacto.
                if actual_i.dato != actual_j.dato:
                    usuarios[actual_i.dato].agregar_contacto(actual_j.dato)
                    indice_usuarios.agregar(actual_i.dato, actual_j.dato)

                actual_j = actual_j.siguiente

            actual_i = actual_i.siguiente

    print("Generando likes simulados...")

    for post_id, post in posts.items():

        # Obtiene los hashtags del post como lista enlazada.
        hashtags = extraer_hashtags(post.texto)
        actual_hashtag = hashtags.cabeza

        while actual_hashtag is not None:
            clave = actual_hashtag.dato.lstrip('#')

            # Obtiene la lista enlazada de usuarios que usaron ese hashtag.
            lista_usuarios = indice_hashtag_usuarios.obtener_lista(clave)

            if lista_usuarios is not None:
                # Recorre nodo por nodo para agregar likes simulados.
                actual_usuario = lista_usuarios.cabeza

                while actual_usuario is not None:
                    # agregar_like ya filtra al autor del post.
                    post.agregar_like(actual_usuario.dato)
                    actual_usuario = actual_usuario.siguiente

            actual_hashtag = actual_hashtag.siguiente

    print(f"Dataset cargado:")
    print(f"  Posts:              {len(posts)}")
    print(f"  Usuarios:           {len(usuarios)}")
    print(f"  Términos indexados: {len(indice_posts.indice)}")

    # Se retornan las stopwords para que main.py no las lea una segunda vez.
    return usuarios, posts, indice_posts, indice_usuarios, stopwords
