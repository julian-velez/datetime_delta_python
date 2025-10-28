# Importamos la clase timedelta del módulo datetime
# timedelta nos permite representar una cantidad de tiempo (diferencia entre dos fechas u horas)
from datetime import timedelta

# Creamos un objeto 'delta' que representa un intervalo de tiempo
# Se pueden sumar días, segundos, microsegundos, milisegundos, minutos, horas y semanas
delta = timedelta(
    days=18,         # 18 días
    seconds=45,      # 45 segundos
    microseconds=200,# 200 microsegundos
    milliseconds=500,# 500 milisegundos (equivalen a 0.5 segundos)
    minutes=10,      # 10 minutos (600 segundos)
    hours=5,         # 5 horas (18,000 segundos)
    weeks=2          # 2 semanas (14 días)
)

# Mostramos solo la cantidad total de días enteros que representa 'delta'
# timedelta convierte todo (semanas, horas, minutos, etc.) a días y segundos internamente
print("total days;", delta.days)
# En este caso:
# 18 días + 14 días (por las 2 semanas) = 32 días totales
# Por eso imprimirá: total days; 32
