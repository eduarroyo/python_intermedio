# 1. Genera un SyntaxError al imprimir una cadena sin paréntesis.
#print("hola" # SyntaxError: '(' was never closed

# 2. Genera un NameError intentando usar una variable no definida.
#print(my_string) # NameError: name 'my_string' is not defined

# 3. Genera un IndexError accediendo a un índice inexistente de una lista.
#my_list=[1,2,3]
#print(my_list[3]) # IndexError: list index out of range

# 4. Genera un ModuleNotFoundError al importar un módulo inexistente.
# import fake_module # ModuleNotFoundError: No module named 'fake_module'

# 5. Genera un AttributeError accediendo a un atributo que no existe.
# class EmptyClass:
#     pass

# emptyObject = EmptyClass()
# print(emptyObject.FakeProperty) # AttributeError: 'EmptyClass' object has no attribute 'FakeProperty'

# 6. Genera un KeyError al acceder a una clave inexistente de un diccionario.
# my_dict = {
#     "prop": "hola"
# }

# my_dict["fake_property"] # KeyError: 'fake_property'

# 7. Genera un TypeError usando tipos incorrectos (índice string en lista).
# my_list = list(1,2,3,4)
# my_list["error"] # TypeError: list expected at most 1 argument, got 4

# 8. Genera un ImportError al importar una función que no existe desde un módulo.
# from fake_module import fake_function # ModuleNotFoundError: No module named 'fake_module'

# 9. Genera un ValueError intentando convertir un string no numérico a entero.
#my_number = int("not_a_number") # ValueError: invalid literal for int() with base 10: 'not_a_number'

# 10. Intenta detectar si un error ocurre usando try-except con un KeyError.
my_dict = {
    "prop": "hola"
}

try:
    my_dict["fake_property"] 
except KeyError as ke:
    print("KeyError error:", ke)