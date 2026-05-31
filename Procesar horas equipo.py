#Matriz definida directamente en el codigo

RECURSOS = [
    ["Ana García", 8, 9, 8, 7, 8],
    ["Luis Pérez", 10, 9, 9, 9, 7],
    ["Marta López", 7, 8, 8, 8, 7],
    ["Carlos Ruiz", 9, 9, 10, 9, 8]
]

UMBRAL = 40

def calcular_total_y_clasificacion(recurso):
    """
    Calcula el total de horas semanales y clasifica la jornada.
    """
    nombre = recurso[0]
    horas = recurso[1:] 
    total = sum(horas)
    
    if total > UMBRAL:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"
    
    return nombre, total, clasificacion

for recurso in RECURSOS:
    nombre, total, clasificacion = calcular_total_y_clasificacion(recurso)
    print(f"{nombre}: {total} horas - {clasificacion}")
