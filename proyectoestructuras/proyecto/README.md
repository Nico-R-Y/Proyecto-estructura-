# Sistema de Gestión de Red Social con Índice Invertido

## 1. Descripción del proyecto

Este proyecto implementa la infraestructura base de un sistema de gestión de red social. Modela usuarios, publicaciones y relaciones entre ellos usando estructuras de datos lineales propias.

El sistema carga un dataset real en formato CSV, procesa publicaciones, elimina stopwords y construye índices invertidos para permitir búsquedas eficientes por términos, hashtags y contactos de usuarios.

La estructura principal es la lista enlazada simple, implementada desde cero. Los diccionarios se usan solo como mapa de acceso por clave, donde cada clave apunta a una lista enlazada propia.

---

## 2. Integrantes

- David Bombal
- Nicolas Rubio
- Rafaella Diaz Miranda

---

## 3. Requisitos de ejecución

- Python 3.8 o superior
- No requiere librerías externas
- Módulos estándar usados: `csv`, `os`, `re`

Para ejecutar el programa, abrir una terminal en la carpeta `proyecto/` y escribir:

```
python main.py
```

o bien:

```
python3 main.py
```

---

## 4. Dataset utilizado

Archivo: `datos/Mental-Health-Twitter.csv`

Dataset de publicaciones de Twitter sobre salud mental, obtenido desde Kaggle.

Contiene aproximadamente 20.000 publicaciones con los campos:

- `post_id`, `post_created`, `post_text`
- `user_id`, `followers`, `friends`, `favourites`, `statuses`, `retweets`

Al ejecutar el programa se cargan:

- Posts: 19881
- Usuarios: 72
- Términos indexados: 22013

### Control de duplicados

Durante la carga del dataset, antes de crear e insertar una publicación, el sistema verifica si el `post_id` ya existe en el diccionario de posts. Si el identificador ya fue cargado previamente, la fila se omite para evitar duplicidad en las publicaciones, en el índice invertido y en las relaciones asociadas.
---

## 5. Consideración sobre datos derivados

El dataset no entrega directamente:

- Lista explícita de amigos de cada usuario.
- Identidad de los usuarios que dieron like a cada publicación.

Por eso, el sistema genera relaciones simuladas usando hashtags compartidos.

### Contactos simulados

Dos usuarios se consideran contactos si usaron al menos un hashtag en común.

Ejemplo:
- Usuario A usa `#anxiety`
- Usuario B usa `#anxiety`
- → Se genera una relación de contacto entre A y B.

### Likes simulados

Un usuario da like a un post si comparte al menos un hashtag con ese post y no es su autor.

Estas relaciones no son datos reales del dataset, sino relaciones generadas por similitud de contenido para cumplir el modelamiento del enunciado.

---

## 6. Estructuras de datos implementadas

### Nodo

Representa cada elemento de una lista enlazada.

Atributos:
- `dato`: valor almacenado.
- `siguiente`: referencia al siguiente nodo (equivalente a un puntero).

### ListaEnlazada

Estructura lineal dinámica implementada desde cero.

Métodos:
- `insertar_sin_repetir(dato)`: inserta al inicio si el dato no existe ya. Complejidad O(n).
- `contiene(dato)`: recorre nodo por nodo buscando el dato. Complejidad O(n).
- `esta_vacia()`: retorna True si no hay nodos.
- `mostrar()`: imprime la lista en formato `dato -> dato -> NULL`.

Se usa para almacenar:
- Posts asociados a un término o hashtag (listas de posteo).
- Contactos simulados de cada usuario.
- Likes simulados de cada post.
- Usuarios asociados a cada hashtag (índice auxiliar).

### Usuario

Representa un perfil de la red social.

Atributos: `user_id`, `seguidores`, `cantidad_amigos`, `estados`, `contactos_simulados` (ListaEnlazada).

### Post

Representa una publicación del dataset.

Atributos: `post_id`, `user_id`, `fecha`, `texto`, `favoritos`, `retuits`, `likes_simulados` (ListaEnlazada).

### IndiceInvertido

Asocia una clave (término, hashtag o user_id) con una lista enlazada de valores.

```
clave -> ListaEnlazada
```

Se construyen tres índices:
- `indice_posts`: término/hashtag → lista enlazada de post_ids.
- `indice_usuarios`: user_id → lista enlazada de contactos simulados.
- `indice_hashtag_usuarios`: hashtag → lista enlazada de user_ids (auxiliar interno).

---

## 7. Procesamiento de texto

Cada publicación pasa por este proceso antes de indexarse:

1. Conversión a minúsculas.
2. Eliminación de URLs, menciones (`@usuario`) y hashtags del texto (los hashtags se indexan aparte).
3. Eliminación de caracteres no alfabéticos.
4. Eliminación de stopwords (cargadas desde `datos/stopwords.txt`).
5. Inserción de términos válidos en la lista enlazada de términos.

Las stopwords también se filtran al procesar las consultas del usuario, para que la búsqueda sea consistente con la indexación.

---

## 8. Organización del proyecto

```
proyecto/
├── main.py
├── README.md
├── datos/
│   ├── Mental-Health-Twitter.csv
│   └── stopwords.txt
├── estructuras/
│   ├── __init__.py
│   ├── lista_enlazada.py
│   ├── usuario.py
│   └── post.py
├── indices/
│   ├── __init__.py
│   └── indice_invertido.py
├── procesamiento/
│   ├── __init__.py
│   ├── cargador.py
│   └── stopwords.py
└── busqueda/
    ├── __init__.py
    └── buscador.py
```

### Descripción de módulos

- `main.py`: punto de entrada. Carga el dataset, construye estructuras y muestra el menú.
- `estructuras/lista_enlazada.py`: implementación de `Nodo` y `ListaEnlazada`.
- `estructuras/usuario.py`: clase `Usuario`.
- `estructuras/post.py`: clase `Post`.
- `indices/indice_invertido.py`: clase `IndiceInvertido`.
- `procesamiento/cargador.py`: carga el CSV, crea usuarios, posts e índices.
- `procesamiento/stopwords.py`: carga stopwords, extrae hashtags y términos usando listas enlazadas propias.
- `busqueda/buscador.py`: búsqueda por términos, hashtags y contactos. Intersección nodo por nodo.

---

## 9. Complejidad aproximada

| Operación | Complejidad |
|---|---|
| Inserción sin duplicados | O(n) — recorre la lista antes de insertar |
| Búsqueda de un término | O(k) — k = posts asociados al término |
| Búsqueda múltiple (intersección) | O(n × m) — n y m = tamaños de las listas |
| Búsqueda de contactos | O(1) acceso + O(c) recorrido — c = cantidad de contactos |

La complejidad O(n) en la inserción es una limitación inherente a la lista enlazada simple sin estructuras auxiliares, lo que es consistente con las restricciones del enunciado.

---

## 10. Gestión de memoria dinámica

Cada nodo se crea dinámicamente al momento de la inserción mediante `Nodo(dato)`. Los nodos se conectan modificando la referencia `siguiente`, que en Python equivale al puntero usado en C/C++.

No se usan listas `[]`, arreglos ni estructuras avanzadas de Python para las listas de posteo, contactos ni likes. Los diccionarios se usan solo como mapa de acceso por clave, tal como permite el enunciado.