import re  # Necesitamos expresiones regulares

def es_palindromo(texto):
    # Quitar TODOS los caracteres no alfanuméricos (espacios, signos, etc.)
    texto_limpio = re.sub(r'[^a-zA-Z0-9]', '', texto).lower()
    return texto_limpio == texto_limpio[::-1]