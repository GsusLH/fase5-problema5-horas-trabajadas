"""Problema 5: total de horas semanales y clasificación de jornada.

Los nombres y las horas son datos ficticios para demostrar la solución.
Cada fila contiene: nombre, lunes, martes, miércoles, jueves y viernes.
"""


def analizar_jornada(horas):
    """Recibe cinco horas diarias y devuelve el total y la clasificación."""
    total = 0
    for horas_dia in horas:
        total = total + horas_dia

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def main():
    # Matriz de cuatro recursos y cinco días por recurso.
    recursos = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Carlos", 9, 9, 8, 9, 9],
        ["Laura", 7, 7, 7, 7, 7],
        ["Miguel", 8, 8, 8, 8, 8.5],
    ]

    print("INFORME DE HORAS SEMANALES")
    print(f"{'Recurso':<12}{'Total (h)':>10}  Clasificación")
    print("-" * 46)

    for recurso in recursos:
        nombre = recurso[0]
        horas = recurso[1:]
        total, clasificacion = analizar_jornada(horas)
        print(f"{nombre:<12}{total:>10.2f}  {clasificacion}")


if __name__ == "__main__":
    main()
