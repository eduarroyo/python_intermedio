# 1. Importa el módulo math y muestra el valor de pi.
import math
print(math.pi)

# 2. Crea un array de números usando numpy y multiplícalo por 3.
import numpy
num_array = numpy.array([2,3,4,5])
print(num_array*3)

# 3. Muestra la versión instalada de numpy.
print(numpy.version.version)

# 4. Realiza una petición HTTP con requests a una API pública y muestra el código de estado.
import requests
response = requests.get(" https://pokeapi.co/api/v2/pokemon-species/")
print(response.status_code)

# 5. Importa una función llamada sum_two_values desde un paquete personalizado mypackage.arithmetics y utilízala.
from my_package import arithmetics
print(arithmetics.sum(4,6))

# 6. Usa pandas para crear un DataFrame con nombres en español.
import pandas as pd
df = pd.DataFrame(["Juan", "Pedro", "Miguel", "Antonio", "José"])

# 7. Ejecuta el comando para instalar el paquete requests desde la terminal.
# pip install requests

# 8. Usa requests para obtener datos de una API y extrae solo los nombres de los primeros Pokémon.
import requests as rq
response = rq.get("https://pokeapi.co/api/v2/pokemon-species")
if(response.status_code == 200):
    names = map(lambda species: species["name"], response.json()["results"])
    print(list(names))

# 9. Muestra todos los paquetes instalados con pip desde la terminal.
# pip list

# 10. Escribe una línea de código que muestre la ayuda sobre el paquete numpy desde Python.
import numpy
help(numpy)
