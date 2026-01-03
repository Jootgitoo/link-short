import string
import random
import os

# Fichero de la base de datos
BBDD_FILE = "src/codes.txt"

def generar_codigo_aleatorio():
    """Genera una cadena aleatoria de 6 caracteres."""
    longitud = 6
    caracteres = string.ascii_letters + string.digits

    codigo = ""

    # _ --> no se utiliza la variable
    for _ in range(longitud):
        codigo += random.choice(caracteres)

    return codigo


def guardar_enlace(url_original):
    """
    Genera el código de enlace cuando sea válido lo guarda en el archivo
    """

    # Asegurar que el inputs sean validos
    if not url_original:
        return "Error: URL vacía"

    intentos = 0
    max_intentos = 10 
    
    while intentos < max_intentos:
        codigo = generar_codigo_aleatorio()
        if not verificar_si_existe(codigo):
            # No existe, podemos usarlo
            try:
                with open(BBDD_FILE, "a") as f:
                    f.write(f"{url_original} | {codigo}\n")
                return f"https://urlcorta.com/{codigo}"
            except Exception as e:
                return f"Error al guardar: {str(e)}"
        intentos += 1
        
    return "Error: No se pudo generar un código único en 10 intentos"

def verificar_si_existe(codigo):
    """Verifica si el código ya está en la base de datos."""
    if not os.path.exists(BBDD_FILE):
        return False
        
    with open(BBDD_FILE, "r") as f:
        for line in f:
            if f" | {codigo}" in line:
                return True
    return False
