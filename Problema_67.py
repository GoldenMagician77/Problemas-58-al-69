# Problema 67: Creciente y decreciente

def ordena_creciente(lista):
    return sorted(lista)

def ordena_decreciente(lista):
    return sorted(lista, reverse=True)

def elimina_por_indice(lista, indice):
    if 0 <= indice < len(lista):
        return lista.pop(indice)
    return None

def elimina_por_dato(lista, dato):
    if dato in lista:
        lista.remove(dato)
    return lista

def estadisticas(lista):
    if not lista:
        return None, None, None
    promedio = sum(lista) / len(lista)
    return promedio, max(lista), min(lista)

def programa():
    lista = []
    while True:
        print('1.Agregar 2.Creciente 3.Decreciente 4.ElimIndice 5.ElimDato 6.Estadisticas 7.Mostrar 0.Salir')
        op = input('Opcion: ')
        if op == '1':
            num = float(input('Numero: '))
            lista.append(num)
        elif op == '2':
            lista = ordena_creciente(lista)
            print(lista)
        elif op == '3':
            lista = ordena_decreciente(lista)
            print(lista)
        elif op == '4':
            indice = int(input('Indice: '))
            eliminado = elimina_por_indice(lista, indice)
            print(eliminado)
        elif op == '5':
            dato = float(input('Dato: '))
            lista = elimina_por_dato(lista, dato)
            print(lista)
        elif op == '6':
            prom, maximo, minimo = estadisticas(lista)
            print(prom, maximo, minimo)
        elif op == '7':
            print(lista)
        elif op == '0':
            break

programa()
