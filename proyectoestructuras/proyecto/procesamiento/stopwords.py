import re
from estructuras.lista_enlazada import ListaEnlazada


# Carga las stopwords desde un archivo de texto, una por línea.
# Usa un set de Python porque solo se necesita consultar si una palabra está o no.
# No es parte de la red social, sino una herramienta auxiliar de filtrado.
def cargar_stopwords(ruta):
    stopwords = set()

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                palabra = linea.strip().lower()
                if palabra:
                    stopwords.add(palabra)

    except FileNotFoundError:
        print(f"Advertencia: no se encontró el archivo de stopwords en '{ruta}'")

    return stopwords


# Extrae los hashtags de un texto y los guarda en una lista enlazada propia.
# Ejemplo: '#anxiety #depression' -> lista enlazada con '#anxiety' y '#depression'
def extraer_hashtags(texto):
    hashtags = ListaEnlazada()

    for coincidencia in re.finditer(r'#\w+', texto):
        hashtags.insertar_sin_repetir(coincidencia.group().lower())

    return hashtags


# Limpia el texto y guarda los términos útiles en una lista enlazada propia.
# Se eliminan URLs, menciones, hashtags y caracteres no alfabéticos.
# Solo se guardan palabras que no sean stopwords y tengan más de 2 letras.
def obtener_terminos(texto, stopwords):
    terminos = ListaEnlazada()

    texto = texto.lower()
    texto = re.sub(r'http\S+', '', texto)
    texto = re.sub(r'#\w+', '', texto)
    texto = re.sub(r'@\w+', '', texto)
    texto = re.sub(r'[^a-záéíóúñ\s]', '', texto)

    palabra = ""

    for caracter in texto:
        if caracter != " ":
            palabra += caracter
        else:
            if palabra and palabra not in stopwords and len(palabra) > 2:
                terminos.insertar_sin_repetir(palabra)
            palabra = ""

    # Agrega la última palabra si quedó algo al final del texto.
    if palabra and palabra not in stopwords and len(palabra) > 2:
        terminos.insertar_sin_repetir(palabra)

    return terminos
