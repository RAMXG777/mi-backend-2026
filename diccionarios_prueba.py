personajes = {"Goku": 24000, "Vegeta": 18000, "Nappa": 7000, "Piccolo": 3000, "Gohan": 880, "Krilin": 900}
clases = {}
for nombre, clase in personajes.items():
    if clase > 1000 and clase < 10000:
        clases[nombre]= "Media"
    
    elif clase < 1000:
        clases[nombre] = "Baja"
    
    else:
        clases[nombre] = "Alta"
print(clases)

clases_comprimidas = {nombre:"Media" if clase >1000 and clase <10000 else "baja" if clase < 1000 else "Alta"  for nombre, clase in personajes.items()}
print(clases_comprimidas) 




