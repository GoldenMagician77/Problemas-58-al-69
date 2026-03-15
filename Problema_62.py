# Problema 62: Funcion parametrizada

def prom():
    print('Ingrese las calificaciones del alumno')
    try:
        calif1 = float(input('Ingrese la primer calificacion: '))
        calif2 = float(input('Ingrese la segunda calificacion: '))
        calif3 = float(input('Ingrese la tercer calificacion: '))
        if calif1 < 0 or calif2 < 0 or calif3 < 0:
            print('Las calificaciones no pueden ser menores a cero')
            return None
        if calif1 > 100 or calif2 > 100 or calif3 > 100:
            print('Las calificaciones no pueden exceder cien puntos')
            return None
        promedio = (calif1 + calif2 + calif3)/3
        print(f'El promedio del alumno es {promedio:.2f}')
        if promedio >= 70:
            print('EL alumno tiene un promedio aprobatorio')
        else:
            print('El alumno se ira a oportunidades extra')
            return promedio
    except ValueError:
        print('Solo se aceptan numeros')
        return None
prom()
