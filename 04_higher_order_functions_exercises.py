# 1. Crea una función que reciba una función y un número, y devuelva el resultado de aplicar la función al número.
def apply_fn(fn, number):
    return fn(number)

print(apply_fn(lambda n: n**2, 7)) # 49

# 2. Crea una función que reciba dos números y una función, y devuelva el resultado de sumar los dos números y aplicar la función.
def apply_fn_to_sum(n1, n2, fn):
    return(fn(n1+n2))

print(apply_fn_to_sum(4,5, lambda n: n**2)) # 81


# 3. Crea una función que devuelva otra función que sume un número fijo.
def add_constant():
    constant = 5
    return lambda n: n+constant

print(add_constant()(3)) # 8

# 4. Usa map() con lambda para multiplicar cada número de una lista por 10.
my_list = list(map(lambda n: n*10, [1,2,3,4]))
print(my_list) # 10, 20, 30, 40

# 5. Usa filter() con lambda para quedarte solo con los números pares.
is_even = lambda n: n%2==0
evens = list(filter(is_even, [1,2,3,4,5,6]))
print(evens)

# 6. Usa reduce() con lambda para obtener la suma total de una lista.
from functools import reduce
sum_two_values = lambda n1, n2: n1+n2
print(reduce(sum_two_values, [1,2,3,4,5])) #15

# 7. Escribe una función que devuelva una función que reciba un nombre y devuelva “Hola, ”.
def fn_greeting():
    return lambda name: f"Hola, {name}"

print(fn_greeting()("Edu")) # "Hola, Edu"

# 8. Crea una función que reciba una lista y una función, y cuente cuántos elementos cumplen con la función.
from functools import reduce
zero_or_possitive = lambda n: n >= 0
def count_criteria(values, criteria):
    return sum(map(criteria, values))

print(count_criteria([-1,0,1], lambda n: n >= 0)) # 2

# 9. Crea una función que reciba dos funciones y un número, y las aplique en orden.
def pipeline(fn1, fn2, value):
    return fn1(fn2(value))

print(pipeline(lambda n: n*2, lambda n: n+1, 5)) # 12
print(pipeline(lambda n: n+1, lambda n: n*2, 5)) # 11

# 10. Crea una función que reciba una lista y una función, y aplique esa función a cada elemento usando un bucle (sin map).
def my_map(values, fn):
    result = []
    for v in values:
        result.append(fn(v))
    return result

print(my_map([1,2,3,4], lambda n: n*2))