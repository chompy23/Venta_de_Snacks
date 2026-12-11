"""Expendedora de snacks"""

from errores import Error_de_id, Error_precio, Error_entrada_invalida, Error_id_repetido
import re
import pandas as pd
from pandas.core.interchange import column

opciones = False
carrito_agrego_snacks = []
lista_snacks = []
dato = []
db_snacks = pd.read_csv(r"D:\Users\sergi\PycharmProjects\PythonProject\db_snacks.csv.csv")
lista_snacks = db_snacks.to_dict('records')


def agrego_snack():
    carga = 's'
    snack_datos = ['snack_id', 'nombre', 'tipo', 'precio']
    dato = []
    while carga == 's':
        # Solicitar y validar el id del snack
        while True:
            try:
                #Validamos que el id del snack sea un número entero y no contenga caracteres especiales ni letras
                snack_ids = input('Ingrese el id del snack: ')
                if not snack_ids.isdigit(): # determinamos si son solo digitos el id del snack
                    raise Error_de_id
                # Evitamos caracteres especiales y letras en el id del snack
                elif not re.fullmatch(r'[0-9]+', snack_ids):
                    raise Error_de_id()

                # Verificamos que no se repita el id del snack en la lista de snacks
                if any(snack['snack_id'] == int(snack_ids) for snack in lista_snacks):
                    raise Error_id_repetido
                else:
                    snack_id = int(snack_ids)
                    dato.append(snack_id)
                    break
            except Error_de_id as e:
                print(f'Error: {type(e).__name__}')
                print(' Por favor, ingrese un valor válido para el id del snack.')
                continue
            except Error_id_repetido as e:
                print(f'Error: {type(e).__name__}')
                print('El id del snack ya existe. Por favor, ingrese un id diferente.')
                continue

        nombre = input('Ingrese el nombre del snack: ')
        dato.append(nombre)
        tipo = input('Ingrese el tipo de snack: ')
        dato.append(tipo)

        while  True:
            try:
                costo = input('Ingrese el precio del snack: ')
                #Verificamos la correcta entrada del precio del snack, evitando letras y caracteres especiales
                if not re.fullmatch(r'[0-9^\.]+', costo):
                    raise Error_precio
                else:
                    precio = float(costo)
                    dato.append(precio)
                    break
            except Error_precio as e:
                print(f'Error: {type(e).__name__}')
                print('Por favor, ingrese un valor válido para el precio del snack.')
                continue


        snack = dict(zip(snack_datos , dato))
        lista_snacks.append(snack)
        dato[:] = []  # Limpiar la lista de datos para el próximo snack
        while True:
            try:
                carga = input('Desea agregar otro snack? (s/n): ')
                if carga.lower() in ['s', 'n']:
                    if carga.lower() == 'n':
                       db_snacks = pd.DataFrame(lista_snacks)
                       print(db_snacks.head())
                       print(db_snacks.info())
                       db_snacks.to_csv(r"D:\Users\sergi\PycharmProjects\PythonProject\db_snacks.csv.csv", index=False, encoding='utf-8', columns=snack_datos)

                       break
                    else:
                        break
                else:
                    raise Error_entrada_invalida
            except Error_entrada_invalida as e:
                print(f'Error: {type(e).__name__}')
                print("Entrada inválida. Por favor, ingrese 's' para sí o 'n' para no.")
                continue


def mostrar_snacks():

    for art in lista_snacks:
        print(f"Snack ID: {art['snack_id']} --Tipo de Snack :  {art['tipo']} --Nombre del Proveedor:  {art['nombre']} --Precio: ${art['precio']:.2f}")

def comprar_snacks():
    mostrar_snacks()
    # Implementamos la compra de snack
    globals()['carrito'] = []
    comprar = 's'
    while comprar == 's':
        try:
            snack_id = input('Ingrese el id del snack que desea comprar: ')
            if not snack_id.isdigit():
                raise Error_de_id
            elif not re.fullmatch(r'[0-9]+', snack_id):
                raise Error_de_id()
            else:
                snack_id = int(snack_id)
                snack_encontrado = next((snack for snack in lista_snacks if snack['snack_id'] == snack_id), None)
                if snack_encontrado:
                    carrito_agrego_snacks.append(snack_encontrado)
                    print(f'Snack agregado al carrito: {snack_encontrado}')
                else:
                    print('Snack no encontrado. Por favor, ingrese un id válido.')
                    continue
        except Error_de_id as e:
            print(f'Error: {type(e).__name__}')
            print('Por favor, ingrese un valor válido para el id del snack.')
            continue
        while True:
            try:
                comprar = input('Desea comprar otro snack? (s/n): ')
                if comprar.lower() in ['s', 'n']:
                    break
                else:
                    raise Error_entrada_invalida
            except Error_entrada_invalida as e:
                print(f'Error: {type(e).__name__}')
                print("Entrada inválida. Por favor, ingrese 's' para sí o 'n' para no.")
                continue

    # Imprimo el Carrito de compras
    for snack in carrito_agrego_snacks:
        print(f"Snack comprado: {snack['tipo']}--{snack['nombre']} - Precio: ${snack['precio']:.2f}")


def mostrar_ticket():
    global total , carrito_agrego_snacks
    total = 0.0
    print(f"\n{'='*60}\nTICKET DE COMPRA\n")
    print(f"Ventas el Popular\n")
    print(f"IVA INCLUIDO\n{'='*60}")
    for item in carrito_agrego_snacks:
        print(f"\n{' '*5}{item['tipo']} {' '*(50 - len(item['tipo']) - len(str(item['precio'])))} ${item['precio']:.2f}{' '*25}")
        total += item['precio']
    print(f"\n{' '*5}TOTAL {' '*(45 - len(str(total)))} ${total:.2f}{' '*25}")
    carrito_agrego_snacks = []  # Limpiar el carrito después de mostrar el ticket, venta finalizada


while True:
    print("\nBienvenido a la Expendedora de Snacks")
    print("1. Agregar snack")
    print("2. Comprar snack")
    print("3. Mostrar ticket")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == '1':
        agrego_snack()
    elif opcion == '2':
        comprar_snacks()
    elif opcion == '3':
        mostrar_ticket()
    elif opcion == '4':
        print("Gracias por usar la Expendedora de Snacks. ¡Hasta luego!")
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")




