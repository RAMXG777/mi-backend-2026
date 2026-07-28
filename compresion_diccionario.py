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

