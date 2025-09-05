"""
Manejo de expresiones regulares
"""

import random
import re

# Lista de palabras para generar el texto aleatorio
palabras = [
    "Hola",
    "mundo",
    "python",
    "expresiones",
    "regulares",
    "ejemplo",
    "buscar",
    "palabra",
    "aleatorio",
    "texto",
]

# Generar un texto aleatorio de 20 palabras
texto = " ".join(random.choices(palabras, k=20))
print("Texto generado:")
print(texto)

# Palabra a buscar
palabra_buscar = "python"

# Buscar la palabra en el texto
resultado = re.search(rf"\b{palabra_buscar}\b", texto)
if resultado:
    print(f"He encontrado la palabra '{palabra_buscar}'")
else:
    print(f"No he encontrado la palabra '{palabra_buscar}'")
