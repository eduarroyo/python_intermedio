# 1. Crea una lambda que sume dos números.
suma = lambda a, b: a + b
print(suma(2,6)) # 8

# 2. Crea una lambda que calcule el cuadrado de un número.
square = lambda n: n**2
print(square(3)) # 9
print(square(4)) # 16

# 3. Crea una lambda que devuelva el mayor de dos números.
bigger = lambda a, b: a if a > b else b
print(bigger(1,2)) # 2
print(bigger(1,1)) # 1
print(bigger(10,1)) # 10

# 4. Crea una lambda que sume 10 a un número dado.
add10 = lambda n: n + 10
print(add10(100)) # 110

# 5. Crea una lambda que devuelva el último carácter de una cadena.
last_char = lambda string: string[-1]
print(last_char("aeiou")) # u

# 6. Crea una lambda que indique si una palabra tiene más de 6 letras.
longer_than_6 = lambda string: len(string)>6
print(longer_than_6("aeiou")) # false
print(longer_than_6("aeioua")) # false
print(longer_than_6("aeiouae")) # true
print(longer_than_6("aeiouaeiou")) # true

# 7. Crea una lambda que convierta una cadena a minúsculas.
to_lowercase = lambda string: string.lower()
print(to_lowercase("AeIoU")) #aeiou

# 8. Crea una lambda que devuelva True si un número es positivo.
is_possitive = lambda n: n > 0
print(is_possitive(-1)) # false
print(is_possitive(0)) # false
print(is_possitive(1)) # true

# 9. Crea una lambda que devuelva "Cadena vacía" si el string está vacío.
is_empty = lambda string: "Cadena vacía" if string == None or len(string) == 0 else None
print(is_empty("")) # "Cadena vacía"
print(is_empty("asdf")) # None
print(is_empty("   ")) # None

# 10. Crea una lambda que calcule el precio final con un impuesto añadido del 21%.
add_vat = lambda ammount: ammount*1.21
print(add_vat(100.0)) # 121.0