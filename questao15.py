x1, y1 = map(float, input("Digite as coordenadas x1 e y1 separadas por espaço: ").split())
x2, y2 = map(float, input("Digite as coordenadas x2 e y2 separadas por espaço: ").split())
distancia = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
print(f"{distancia:.4f}")
