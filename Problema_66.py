# Problema 66: Aprobados y reprobados

def Alumnos():
    print('Introduzca a los alumnos y sus respectivas calificaciones')
    aprobados = []
    reprobados = []
    try:
        clase = int(input('Cantidad de alumnos en la clase: '))
        print(f'Ingrese los datos de los alumnos')
        for i in range(clase):
            print(f'Alumno {i+1}')
            nom = str(input('Nombre del alumno: ')).strip().title()
            while True:
                try:
                    calif = float(input('Ingrese la calificacion: '))
                    if 0 <= calif <= 100:
                        break
                    print('Solo se permiten calificaciones mayores a 0 y menores a 100')
                except ValueError:
                    print('Solo se permiten numeros')
            if calif >= 70:
                aprobados.append((nom, calif))
            else:
                reprobados.append((nom, calif))
        print(f'La cantidad de alumnos reprobados es de {len(reprobados)}')
        for repro in reprobados:
            print(f'{repro[0]}:{int(repro[1])}')  # Sin decimales
        return aprobados, reprobados
    except ValueError:
        print('Error')
        return [], []
Alumnos()
