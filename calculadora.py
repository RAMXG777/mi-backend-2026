def division_segura( a,  b):
    try:
        float(a)
        float(b)
        
        return a / b
    
    
    except ZeroDivisionError:
        
            return None

        
    
    except ValueError:
        

           return None

def calculadora():
    
    while True:
        entrada = input("Número 1 (o salir)")

        if entrada == "salir":
            break
        
        try:
            a = float(entrada)
        
        except ValueError:
            print("Eso no es un número")
            continue
        entrada2 = input("Número 2 (o salir)")

        if entrada2 == "salir":
            break
        
        try:
            b = float(entrada2)
        
        except ValueError:
            print("Eso no es un número:")
            continue
        
        op = input("Operación (+, -, *, /)")

        if op == "+":
            print(a + b)
        
        elif op == "-":
            print(a - b)
        
        elif op == "*":
            print(a * b)
        
        elif op == "/":
           resultado = division_segura(a, b)
           if resultado is None:
               print("No se puede dividir entre cero")

           else:
               print(resultado)
        else:
            print("Operación no válida")

calculadora()


        
            