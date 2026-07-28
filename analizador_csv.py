import requests
import csv
from io import StringIO

def analizar_csv():
    try:

        url= "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

        respuesta = requests.get(url)
        respuesta.raise_for_status()

        contenido = StringIO(respuesta.text)
        lector = csv.DictReader(contenido)

        totales = []
        propinas_grandes = []

        for fila in lector:
            try:
                total = float(fila["total_bill"])
                tip = float(fila["tip"])
                totales.append(total)

                if tip > 5.0:
                    propinas_grandes.append(tip)
            except ValueError:
                continue
        
        if totales:
            promedio = sum(totales) / len(totales)
        else:
            promedio = None
        
        with open("resultado.txt", "w") as archivo:
            archivo.write(f"El promedio de total_bill es: {promedio}")
        
        with open("propinas_grandes.txt", "w") as archivo:
            archivo.write("Propinas mayores a 5 dólares:\n")
            for tip in propinas_grandes:
                archivo.write(f"{tip}\n")
        
        print(" Archivos creados: resultado.txt y propinas_grandes.txt")
    
    except requests.exceptions.RequestException as e:
        print(f" Error de descarga: {e}")
    except KeyError as e:
        print(f"Columna no encontrada: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    analizar_csv()


