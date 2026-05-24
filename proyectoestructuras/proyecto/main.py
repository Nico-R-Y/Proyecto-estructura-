from procesamiento.cargador import cargar_dataset
from busqueda.buscador import Buscador
import os

# Rutas de los archivos de datos.
RUTA_CSV       = os.path.join(os.path.dirname(__file__), 'datos', 'Mental-Health-Twitter.csv')
RUTA_STOPWORDS = os.path.join(os.path.dirname(__file__), 'datos', 'stopwords.txt')


# Muestra el menú de opciones al usuario.
def menu():
    print("=" * 60)
    print("   SISTEMA DE GESTIÓN DE RED SOCIAL - ÍNDICE INVERTIDO")
    print("=" * 60)
    print()
    print("  1. Buscar publicaciones por término(s)")
    print("  2. Buscar publicaciones por hashtag")
    print("  3. Buscar contactos simulados de un usuario")
    print("  4. Listar usuarios disponibles")
    print("  5. Mostrar lista enlazada del índice invertido")
    print("  6. Salir")
    print()


def main():
    # Carga el dataset y construye todas las estructuras.
    # Las stopwords se retornan desde cargar_dataset para no leerlas dos veces.
    usuarios, posts, indice_posts, indice_usuarios, stopwords = cargar_dataset(
        RUTA_CSV, RUTA_STOPWORDS
    )

    buscador = Buscador(usuarios, posts, indice_posts, indice_usuarios, stopwords)

    while True:
        print()
        menu()

        opcion = input("Ingrese opción (1-6): ").strip()

        if not opcion.isdigit() or opcion not in ('1', '2', '3', '4', '5', '6'):
            print("  Opción no válida. Ingrese un número del 1 al 6.")
            continue

        if opcion == '1':
            consulta = input("Ingrese término(s) a buscar: ").strip()
            if consulta:
                print()
                lista_ids = buscador.buscar_posts_por_termino(consulta)
                buscador.mostrar_posts(lista_ids)

        elif opcion == '2':
            hashtag = input("Ingrese hashtag (con o sin #): ").strip()

            # Agrega # si el usuario no lo escribió.
            if not hashtag.startswith('#'):
                hashtag = '#' + hashtag

            print()
            lista_ids = buscador.buscar_posts_por_termino(hashtag)
            buscador.mostrar_posts(lista_ids)

        elif opcion == '3':
            user_id = input("Ingrese user_id: ").strip()
            print()
            lista_contactos = buscador.buscar_contactos_por_usuario(user_id)
            buscador.mostrar_contactos(user_id, lista_contactos)

        elif opcion == '4':
            print()
            print(f"  Usuarios disponibles ({len(usuarios)}):")

            # Recorre el diccionario directamente sin convertirlo a lista Python.
            contador = 0
            for uid in usuarios:
                if contador >= 20:
                    break
                print(f"  - {uid}")
                contador += 1

            if len(usuarios) > 20:
                print(f"  ... y {len(usuarios) - 20} más")

        elif opcion == '5':
            termino = input("Ingrese término para ver su lista enlazada: ").strip().lower()

            lista = indice_posts.indice.get(termino)

            if lista:
                print(f"\n  '{termino}' -> ", end="")
                lista.mostrar()
                print(f"  Total posts: {lista.tamanio}")
            else:
                print(f"  El término '{termino}' no está en el índice.")

        elif opcion == '6':
            print("  Saliendo del programa.")
            break


# Ejecuta main solo si este archivo se corre directamente.
if __name__ == '__main__':
    main()
