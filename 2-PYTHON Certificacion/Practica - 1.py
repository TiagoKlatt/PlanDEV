# Veremos fundamentos y bases de python.

# PYTHON tiene un nivel de abstraccion y hace que el lenguaje entienda todo como un OBJETO.
# Es decir que los campos, registros, secuentcias, todo esta interpretado.

# Variables
nombre = "José"
apellido = "Cardozo"
edad = 23
peso = 75.7 
monotributista = True

print(type(nombre))
print(type(apellido))
print(type(edad))
print(type(peso))
print(type(monotributista))


# Algo que hace python es que no nos pide que definamos que tipo de dato llevara la variable, se sobre entiende por el dato doy.
edad = "hola"            # Pero ojo que puede cambiar más adelante.
print(type(edad))

# Python tiene CONSTANTES? No.
# En python usamos una Convencion, Y ES LA DE definir una variable en mayúsculas para un dato que no cambiara, osea será CONSTANTE. 
PI = 13.1416
IVA = 21
#SNAKE_CAKE: Metodo de escritura por si necesitamos nombres largos, usamos _ para separar las palabra. 

# Reasignar variables
variable_1 = 200
variable_2 = 5 

variable_2 = variable_1

