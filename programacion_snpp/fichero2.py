from urllib import request
from urllib.error import URLError

def obtener_contenido(url):
    try:
        # Añadimos cabecera para simular navegador
        req = request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        
        with request.urlopen(req) as f:
            contenido = f.read().decode('utf-8')
            return contenido

    except URLError as e:
        return f'Error al acceder a la URL: {e}'

def contar_palabras(url):
    contenido = obtener_contenido(url)
    
    if contenido.startswith('Error'):
        return contenido
    
    return len(contenido.split())

url = 'https://es.wikipedia.org/wiki/Python'

print("Número de palabras:", contar_palabras(url))