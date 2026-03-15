# Proble 64: Multiplo

def EsMultiplo():
    print('Ingrese los numeros a comparar')
    try:
        num1 = int(input('Ingrese el primer valor: '))
        num2 = int(input('Ingrese el segundo valor: '))
        if num2 == 0:
            print('No es posible dividir por cero')
            return False
        if num1 % num2 == 0:
            print(f'El numero {num1} es multiplo de {num2}')
            return True
        else:
            print(f'El numero {num1} no es multiplo del {num2}')
            return False
    except ValueError:
        print('Solo se permiten valores numericos')
        return None
EsMultiplo()
