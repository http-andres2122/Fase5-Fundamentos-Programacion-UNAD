# ==============================================================================
# Nombre del estudiante: Ivan Andres Barbosa Beltran
# Grupo: 1057
# Programa: FUNDAMENTOS DE PROGRAMACIÓN
# Código Fuente: autoría propia
# Fase 5 - Evaluación Final POA
# Problema 5: Cálculo de horas semanales por recurso y clasificación de jornada
# Versión de Python: 3.14.0
# ==============================================================================

# Constante que define el límite máximo de la jornada laboral estándar
LIMITE_HORAS_ESTANDAR = 40

# Matriz inicial con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
MATRIZ_EQUIPO = [
    ["Carlos Mendoza", 8, 8, 9, 8, 9],     # Total: 42 horas -> Sobretiempo
    ["Laura Gómez", 8, 8, 8, 8, 8],        # Total: 40 horas -> Horario estándar
    ["Andrés Silva", 9, 10, 8, 9, 8],      # Total: 44 horas -> Sobretiempo
    ["Sofía Ramírez", 7, 8, 8, 7, 8]       # Total: 38 horas -> Horario estándar
]


def calcular_horas_semanales(registro_recurso):
    """
    Calcula la suma total de horas trabajadas de lunes a viernes para un recurso.

    Parámetros:
        registro_recurso (list): Fila de la matriz con el nombre en el índice 0
                                 y las horas diarias en los índices 1 a 5.

    Retorna:
        int | float: Suma total de horas trabajadas durante la semana.
    """
    total_horas = 0
    # Se recorren únicamente las columnas numéricas (índices 1 al 5)
    for indice_dia in range(1, len(registro_recurso)):
        horas_dia = registro_recurso[indice_dia]
        if horas_dia < 0:
            raise ValueError(f"Las horas registradas para {registro_recurso[0]} no pueden ser negativas.")
        total_horas += horas_dia
    return total_horas


def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral según el límite semanal establecido (40 horas).

    Parámetros:
        total_horas (int | float): Cantidad total de horas trabajadas en la semana.

    Retorna:
        str: 'Sobretiempo' si supera las 40 horas; 'Horario estándar' en caso contrario.
    """
    if total_horas > LIMITE_HORAS_ESTANDAR:
        return "Sobretiempo"
    return "Horario estándar"


def generar_reporte_jornadas(matriz_datos):
    """
    Procesa la matriz de trabajo del equipo y muestra en consola el informe
    con el nombre del recurso, el total de horas y su clasificación laboral.

    Parámetros:
        matriz_datos (list[list]): Matriz bidimensional con los registros semanales.
    """
    print("=" * 72)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 72)
    print(f"{'Recurso':<22} | {'Horas Semanales':<17} | {'Clasificación de Jornada'}")
    print("-" * 72)

    for fila_recurso in matriz_datos:
        try:
            nombre_recurso = fila_recurso[0]
            horas_totales = calcular_horas_semanales(fila_recurso)
            estado_jornada = clasificar_jornada(horas_totales)

            print(f"{nombre_recurso:<22} | {horas_totales:>11} hrs   | {estado_jornada}")
        except (ValueError, IndexError, TypeError) as error:
            print(f"Error al procesar el registro {fila_recurso}: {error}")

    print("=" * 72)


if __name__ == "__main__":
    generar_reporte_jornadas(MATRIZ_EQUIPO)