print('Mi primera calculadora')

#con esto haré las sumas
def sum(x,y):
    return x+y

#Con esto haré las restas
def resta(x,y):
    return x-y

#Con esto haré las multiplicaciones
def multiplica(x,y):
    return x*y

#Con esto haré divisiones
def divide(x,y):
    return x/y

print ('Select operation')
print ('1.Suma')
print('2.Resta')
print('3.Multiplica')
print('4.Divide')

while True:
    #inicio del loop de calculadora
    elige = input("Inserta operación(1/2/3/4): ")

    if elige in ('1','2','3','4'):
        try:
            num1 = float(input('pon el primer número: '))
            num2= float(input('pon el segundo número: '))
        except ValueError:
            print('Error. Por favor pon un número')

        if elige == '1':
            print(num1, '+', num2, '=', sum1(num1,num2))

    
        elif elige=='2':
            print(num1,'-', num2, '=', resta(num1,num2))

        elif elige=='3':
            print(num1, '*', num2, '=', multiplica(num1,num2))

        elif elige=='4':
            print(num1,'/', num2,'=', divide(num1,num2))

        siguiente_calculo = input('¿Desea hacer otra operación?(Sí/No):')
        if siguiente_calculo == 'No':
            break

        elif siguiente_calculo == 'Sí':
            pass

        else:
            print("Invalid Input")
