# 1. Crea un archivo de texto y escribe en él la frase "Hola desde Python".
# try:
#     fw = open("hola.txt", "w")
#     fw.write("Hola desde Python\n")
# finally:
#     fw.close()


# 2. Abre un archivo y lee todo su contenido.
# try:
#     fr = open("hola.txt", "r")
#     saludo = fr.read()
#     print(saludo.strip())
# finally:
#     fr.close()

# 3. Añade una nueva línea al final del archivo con el texto "Línea añadida".
# try:
#     fa = open("hola.txt", "a")
#     fa.writelines("Línea añadida")
# finally:
#     fa.close()

# 4. Lee solo los primeros 10 caracteres del archivo.
# try:
#     fr = open("hola.txt")
#     chars = fr.read(10)
#     print(chars)
# finally:
#     fr.close()

# 5. Usa seek para volver al inicio del archivo y leer desde ahí.
# try:
#     fr = open("hola.txt")
#     chars = fr.read(10)
#     print(chars)
#     fr.seek(0)
#     chars2 = fr.read(15)
#     print(chars2)
# finally:
#     fr.close()

# 6. Lee e imprime el contenido línea por línea usando readline.
# with open("hola.txt", "r") as fr:
#     for line in fr:
#         print(line.strip())

# 7. Lee todas las líneas del archivo en una lista y recórrelas con un bucle.
# with open("hola.txt", "r") as fr:
#     lines = fr.readlines()
#     for l in lines:
#         print(l.strip())

# 8. Crea un archivo nuevo que sobrescriba si ya existe, y escribe varias líneas.
# with open("letras.txt", "w") as fw:
#     fw.write("asdfasdf\n")
#     fw.write("qweqerw\n")
#     fw.write("zcvzxcv\n")
#     fw.close()