# ==========================================
# SIRA
# Sistema Integral de Registro Académico
# ==========================================

def calcular_porcentaje_asistencia(asistencias, clases_programadas):
    if clases_programadas == 0:
        return 0
    return (asistencias / clases_programadas) * 100


def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def determinar_estado(promedio, asistencia):
    if asistencia < 80:
        return "REPROBADO POR ASISTENCIA"

    if promedio >= 51:
        return "APROBADO"

    return "REPROBADO POR NOTA"


total_estudiantes = 0
aprobados = 0
reprobados_nota = 0
reprobados_asistencia = 0

print("=" * 50)
print("SIRA - SISTEMA INTEGRAL DE REGISTRO ACADEMICO")
print("=" * 50)

continuar = "S"

while continuar.upper() == "S":

    print("\nREGISTRO DE ESTUDIANTE")

    nombre = input("Nombre del estudiante: ")

    clases_programadas = int(
        input("Cantidad de clases programadas: ")
    )

    asistencias = int(
        input("Cantidad de asistencias: ")
    )

    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 3: "))

    porcentaje_asistencia = calcular_porcentaje_asistencia(
        asistencias,
        clases_programadas
    )

    promedio = calcular_promedio(
        nota1,
        nota2,
        nota3
    )

    estado = determinar_estado(
        promedio,
        porcentaje_asistencia
    )

    print("\n----- REPORTE DEL ESTUDIANTE -----")
    print("Nombre:", nombre)
    print("Promedio:", round(promedio, 2))
    print("Asistencia:", round(porcentaje_asistencia, 2), "%")
    print("Estado:", estado)

    total_estudiantes += 1

    if estado == "APROBADO":
        aprobados += 1

    elif estado == "REPROBADO POR NOTA":
        reprobados_nota += 1

    else:
        reprobados_asistencia += 1

    continuar = input(
        "\n¿Desea registrar otro estudiante? (S/N): "
    )

print("\n")
print("=" * 50)
print("REPORTE GENERAL")
print("=" * 50)
print("Total estudiantes:", total_estudiantes)
print("Aprobados:", aprobados)
print("Reprobados por nota:", reprobados_nota)
print("Reprobados por asistencia:", reprobados_asistencia)

if total_estudiantes > 0:
    porcentaje_aprobados = (
        aprobados / total_estudiantes
    ) * 100

    print(
        "Porcentaje de aprobacion:",
        round(porcentaje_aprobados, 2),
        "%"
    )

print("=" * 50)
print("FIN DEL PROGRAMA")

