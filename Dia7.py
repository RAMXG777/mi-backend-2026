lista = [10,2,3,4,56,60,4]
numeros = []

numeros= [ individual*2 for individual in lista if individual >= 10 ]
print(numeros)

edades = {"Ana": 25, "Luis": 30, "Carlos": 18, "Marta": 22}

nuevo_dic = {}

for nombre, edad in edades.items():
    if edad >= 21:
        nuevo_dic[nombre]= "Mayor"
    
    else:
        nuevo_dic[nombre] = "Menor"
print(nuevo_dic)

dic_comprimido = {nombre : "Mayor" if edad >= 21 else "Menor" for nombre, edad in edades.items()}
print(dic_comprimido)

matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

aplanada = []

for fila in matriz:
    for elemento in fila:
        aplanada.append(elemento)
print(aplanada)

aplanada_comprimida = [elemento for fila in matriz for elemento in fila]
print(aplanada_comprimida)