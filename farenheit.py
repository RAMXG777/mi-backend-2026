def  celsius_a_farenheit(grados: float) -> float:
    
    try:
        farenheit = (grados * 9/5) + 32
        return farenheit
    except TypeError:
        return None


print(celsius_a_farenheit("hola"))