# =========================================
# FASE 5 - PROBLEMA 4
# Fundamentos de Programación
# Victor Manuel Osorio Parra
# Grupo 213022_847
# =========================================

# Matriz con información:
# [Título, Año, Calificación, Género]

videoteca = [
   ["Interestelar", 2014, 9, "Ciencia Ficción"],
   ["Avengers Endgame", 2019, 8, "Acción"],
   ["Titanic", 1997, 7, "Drama"],
   ["Joker", 2019, 9, "Drama"],
   ["Avatar", 2022, 8, "Ciencia Ficción"],
   ["Frozen", 2013, 6, "Animación"],
   ["Top Gun Maverick", 2022, 9, "Acción"]
]

# Función para contar títulos
def contar_titulos(matriz, calificacion_minima, anio_minimo):

   contador = 0

   for titulo in matriz:

      anio = titulo[1]
      calificacion = titulo[2]

      if calificacion >= calificacion_minima and anio >= anio_minimo:
         contador += 1

   return contador


# Datos solicitados al usuario
calificacion_minima = int(input("Ingrese la calificación mínima: "))
anio_minimo = int(input("Ingrese el año mínimo: "))

# Se llama a la función para contar los títulos
resultado = contar_titulos(
   videoteca,
   calificacion_minima,
   anio_minimo
)

# Resultado final
print("\nCantidad de títulos encontrados:", resultado)