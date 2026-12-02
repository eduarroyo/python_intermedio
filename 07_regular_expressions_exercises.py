import re

# 1. Busca si una cadena empieza por "Hola".
my_string_match = "Hola esto es un ejemplo que sí encaja"
my_string_no_match = "Este ejemplo no encaja"
does_match = re.match("^Hola", my_string_match)
start, end = does_match.span()
does_not_match = re.match("^Hola", my_string_no_match)
print(does_match, my_string_match[start:end], does_match.span()) #<re.Match object; span=(0, 4), match='Hola'>
print(does_not_match) # None

# 2. Busca la palabra "Python" en una cadena aunque esté en minúsculas.
my_string = "Glory to the mighty Monty python"
print(re.search("Python", my_string, re.I))

# 3. Encuentra todas las apariciones de la palabra "curso" en una cadena.
my_string = "Bienvenido al curso de Python. En este curso vamos a aprender Python."
print(re.findall("curso", my_string))

# 4. Reemplaza todas las apariciones de "lección" por "LECCIÓN".
my_string = "Esta es la lección de expresiones regulares. Es una lección dífícil."
print(re.sub("lección", "LECCIÓN", my_string))

# 5. Divide un texto en partes separadas por comas.
my_string = "hola,adios,hasta luego,hasta mañana"
print(re.split(",", my_string))

# 6. Busca la primera palabra que comience con "A" o "a".
my_string = "Encuentra todas las apariciones de la palabra \"curso\" en una abreviada cadena"
print(re.search(r"\b[a]\w*", my_string, re.I))

# 7. Encuentra todas las palabras en una cadena que terminen en "ción".
my_string = "Reemplaza todas las apariciones de \"lección\" por \"LECCIÓN\"."
print(re.findall(r"\w+ción\b", my_string, re.I))

# 8. Verifica si una cadena contiene solo números.
just_numbers = "12346732467"
normal_string = "asdf 234 lkj123 asdf"
print(re.match(r"\d+", just_numbers)) # match
print(re.match(r"\d+", normal_string)) # None

# 9. Reemplaza todos los números de una cadena por el texto "[número]".
my_string = "asdf 234 lkj123 asdf"
print(re.sub(r"\d+", "[número]", my_string))

# 10. Encuentra todas las palabras de 4 letras exactas en una cadena.
my_string = "asdf fds 2346 lkj123 zasd zxcvsczxcv"
print(re.findall(r"\b[a-z]{4}\b", my_string, re.I))
