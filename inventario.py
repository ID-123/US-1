x = True

print('-- Datos --')


# Repite hasta que el usuario decida salir.
while x:
    
    # Rectifica si el valor ingresado a la variable es correcto, de lo contrario vuelve a solicitarlo.
    try:

        # Solicita los datos al usuario.
        nombre = input('Ingrese el nombre: ')
        precio = float(input('Ingrese el valor: '))
        cantidad = int(input('Ingrese la cantidad: '))
    
    except ValueError:
        print('\nDatos inválidos, intente de nuevo.\n')
        continue

    # Calcula el costo  
    costo_total = precio * cantidad
    
    # Muestra una dscripción del pedido. 
    print(f'\nProducto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Costo total: {costo_total}\n')

    # Pregunta si desea continuar
    seguir = input('\n¿Desea calcular algo más? (s/n) \n-- ')

    # Si desea continuar, vuelve al ciclo.
    if seguir == 's':
        continue
    
    # Si no desea continuar, termina el ciclo.
    elif seguir == 'n':
        print('\nAdiós.')
        x = False
    
'''
Primero, se le solicitan los datos del producto al usuario (nombre, precio, cantidad) 
para luego calcular el costo de X cantidad de productos y retornar un mensaje mostrando el nombre, precio unitario 
cantidad a llevar y precio total del pedido.

Luego, se pregunta al usuario si quiere calcular otro producto y dependiendo la respuesta repite el ciclo anterior o termina el proceso.
'''