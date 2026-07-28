import math
def raiz_cuadrada(x: float ) -> float | None:
    try:
         return math.sqrt(x)
    except ValueError:
        return None
    
    except TypeError:
        return None

print(raiz_cuadrada("texto"))
