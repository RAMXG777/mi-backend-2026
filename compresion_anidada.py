matriz = [[5, 0, 30], [40, -50 , 200], [ 1000, -80, 90]]

org_comprimida = [valor / 2 for fila in matriz for valor in fila if valor >= 10 and valor <= 100]
print(org_comprimida)



