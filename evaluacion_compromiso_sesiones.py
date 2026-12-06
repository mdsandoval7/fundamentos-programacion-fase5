"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes

Cada fila de la matriz tiene el formato:
[ID del Cliente, Duración de la sesión (segundos), Número de clics]
"""

# ----------------------------------------------------------------------
# Constantes de la lógica de negocio (fáciles de ajustar)
# ----------------------------------------------------------------------
DURACION_ALTA = 180   # Alto: duración > 180
CLICS_ALTOS = 8       # Alto: clics > 8
DURACION_BAJA = 60    # Bajo: duración < 60
CLICS_BAJOS = 3       # Bajo: clics < 3


# ----------------------------------------------------------------------
# Módulo (función) de clasificación
# ----------------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración y los clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ----------------------------------------------------------------------
# Módulo (función) que muestra el informe
# ----------------------------------------------------------------------
def mostrar_informe(sesiones):
    """Recorre la matriz y muestra ID del cliente y su compromiso final."""
    print("=" * 40)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        compromiso = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{compromiso:<15}")

    print("=" * 40)


# ----------------------------------------------------------------------
# Programa principal
# ----------------------------------------------------------------------
def main():
    # Matriz: [ID del Cliente, Duración (seg), Número de clics]
    sesiones = [
        [101, 250, 12],  # Alto
        [102, 45, 10],   # Bajo (duración < 60)
        [103, 120, 5],   # Medio
        [104, 300, 2],   # Bajo (clics < 3)
        [105, 180, 9],   # Medio (180 no es > 180)
        [106, 200, 8],   # Medio (8 no es > 8)
        [107, 60, 3],    # Medio (valores límite de Bajo)
        [108, 400, 20],  # Alto
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()