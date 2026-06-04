# SIRA - Sistema Integral de Registro Académico

## Integrantes

- Onyl Harel Alcon Flores
- Miguel Choque Nina
- Jhostin Ignacio Gonzales Apaza
- Carlos Enrique Mamani Mamani
- Dariel Edison Huanca Estrella

---

# Descripción

El Sistema Integral de Registro Académico (SIRA) es una aplicación desarrollada para ayudar en el control de asistencia y seguimiento del rendimiento académico de los estudiantes.

El sistema surge como una propuesta de solución a una problemática frecuente en el ámbito universitario: la dificultad para llevar un control organizado de las asistencias y las calificaciones obtenidas durante el semestre.

Mediante el registro de información académica, el programa permite calcular automáticamente porcentajes de asistencia, promedios de calificaciones y determinar el estado académico de cada estudiante.

---

# Problemática Identificada

Durante el análisis realizado por el grupo se identificó que muchos estudiantes no llevan un control adecuado de:

- Sus asistencias a clases.
- Sus calificaciones acumuladas.
- Su promedio académico.
- Su situación académica general.

Esta falta de seguimiento puede ocasionar errores en los cálculos, desconocimiento del rendimiento académico y dificultades para tomar decisiones oportunas durante el semestre.

---

# Solución Propuesta

Como solución a esta problemática se desarrolló SIRA, un sistema capaz de:

- Registrar estudiantes.
- Registrar asistencia.
- Registrar calificaciones.
- Calcular automáticamente porcentajes de asistencia.
- Calcular promedios académicos.
- Determinar si un estudiante aprueba o reprueba.
- Mostrar reportes individuales.
- Generar estadísticas generales.

---

# Funcionamiento del Programa

El programa solicita al usuario la siguiente información:

1. Nombre del estudiante.
2. Cantidad de clases programadas.
3. Cantidad de asistencias registradas.
4. Tres calificaciones académicas.

Una vez ingresados los datos, el sistema realiza automáticamente los cálculos correspondientes y muestra un reporte con:

- Nombre del estudiante.
- Porcentaje de asistencia.
- Promedio académico.
- Estado académico final.

El programa permite registrar múltiples estudiantes en una misma ejecución.

Al finalizar, genera un reporte general con estadísticas de todos los registros realizados.

---

# Requisitos para la Ejecución

Para ejecutar el programa es necesario contar con Python 3 instalado en el dispositivo.

Verificar instalación:

```bash
python --version
```

o

```bash
python3 --version
```

---

# Ejecución del Programa

Ubicarse dentro de la carpeta del proyecto y ejecutar:

```bash
python main.py
```

o

```bash
python3 main.py
```

---

# Ejemplo de Uso 1

Entrada:

```text
Nombre del estudiante: Juan Pérez

Cantidad de clases programadas: 40

Cantidad de asistencias: 36

Nota 1: 70
Nota 2: 65
Nota 3: 80
```

Resultado:

```text
Nombre: Juan Pérez

Promedio: 71.67

Asistencia: 90.00 %

Estado: APROBADO
```

---

# Ejemplo de Uso 2

Entrada:

```text
Nombre del estudiante: María Flores

Cantidad de clases programadas: 40

Cantidad de asistencias: 20

Nota 1: 90
Nota 2: 95
Nota 3: 88
```

Resultado:

```text
Nombre: María Flores

Promedio: 91.00

Asistencia: 50.00 %

Estado: REPROBADO POR ASISTENCIA
```

---

# Reporte General

Al concluir el registro de estudiantes, el sistema muestra información estadística general:

- Total de estudiantes registrados.
- Cantidad de aprobados.
- Cantidad de reprobados por nota.
- Cantidad de reprobados por asistencia.
- Porcentaje general de aprobación.

---

# Objetivo del Proyecto

Aplicar los conocimientos adquiridos en la asignatura de Programación I mediante el desarrollo de una solución informática orientada al control académico y seguimiento del rendimiento estudiantil.

---

# Estado del Proyecto

Versión académica desarrollada para la asignatura de Programación I.

