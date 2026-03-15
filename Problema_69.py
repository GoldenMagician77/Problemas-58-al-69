# Problema 69: Validacion de email

def Email():
    email = input('Ingrese su email: ')
    if EmailValid(email):
        print('Email valido')
    else:
        print('Email no valido')

def EmailValid(email):
    return '@' in email

Email()
