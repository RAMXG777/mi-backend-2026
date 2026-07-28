def division_segura( a,  b):
    try:
        float(a)
        float(b)
        
        return a / b
    
    
    except ZeroDivisionError:
        
            return None

        
    
    except ValueError:
        

           return None

print(division_segura(10,0))
    


