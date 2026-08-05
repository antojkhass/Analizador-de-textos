texto = input("Ingresa un texto de al menos 10 palabras:")

num_caracteres = len(texto)

num_espacios = texto.count(" ")
num_caracteres_sin_espacio = num_caracteres - num_espacios

num_a = texto.count("a")
num_e = texto.count("e")
num_i = texto.count("i")
num_o = texto.count("o")
num_u = texto.count("u")
num_vocales = num_a + num_e + num_i + num_o + num_u

num_palabras = num_espacios + 1

primer_espacio = texto.find(" ")
sin_primera_palabra = texto[primer_espacio + 1:]

guiones = texto.replace(" ", "-")

viceversa = texto.swapcase()

print(f"El número de caracteres es {num_caracteres}")
print(f"Y si no contamos los espacios tienes {num_caracteres_sin_espacio} caracteres")
print(f"De los caracteres de texto, hay {num_vocales} que son vocales")
print(f"Si contamos las palabras, tu texto tiene {num_palabras} palabras")
print(f"Eliminando la primera palabra, queda así: {sin_primera_palabra}")
print(f"Si cambiamos espacios por guiones, se ve así: {guiones}")
print(f"Cambiando mayusculas por minusculas, queda: {viceversa}")