"""Expendedora de snacks"""

opciones = False
carrito_agrego_snacks = []
lista_snacks = []

class  Error_de_id(Exception):
    pass
class Error_precio(Exception):
    pass
class Error_entrada_invalida(Exception):
    pass

def agrego_snack():
    dato = []
    carga = 's'
    snack_datos = ['snack_id', 'nombre', 'tipo', 'precio']
    while carga == 's':
        while  True:
            try:
                snack_id = input('Ingrese el id del snack: ')
                if not snack_id.isdigit():
                    raise Error_de_id
                else:
                    snack_id = int(snack_id)
                    break
            except Error_de_id as e:
                print(f'Error: {type(e).__name__}')
                print(' Por favor, ingrese un valor válido para el id del snack.')
                continue
        nombre = input('Ingrese el nombre del snack: ')
        tipo = input('Ingrese el tipo de snack: ')
        while  True:
            try:
                precio = input('Ingrese el precio del snack: ')
                if not precio.isdigit():
                    raise Error_precio
                else:
                    precio = float(precio)
                    break
            except Error_precio as e:
                print(f'Error: {type(e).__name__}')
                print('Por favor, ingrese un valor válido para el precio del snack.')
                continue
        dato.append(snack_id)
        dato.append(nombre)
        dato.append(tipo)
        dato.append(precio)
        snack = dict(zip(snack_datos , dato))
        lista_snacks.append(snack)
        while True:
            try:
                carga = input('Desea agregar otro snack? (s/n): ')
                if carga.lower() in ['s', 'n']:
                    break
                else:
                    raise Error_entrada_invalida
            except Error_entrada_invalida as e:
                print(f'Error: {type(e).__name__}')
                print("Entrada inválida. Por favor, ingrese 's' para sí o 'n' para no.")
                continue


def mostrar_snacks():
    for art in lista_snacks:
        print(art)

def comprar_snacks():
    mostrar_snacks()
    # Implementamos la compra de snack
    #globals()['carrito'] = []
    comprar = 's'
    while comprar == 's':
        try:
            snack_id = input('Ingrese el id del snack que desea comprar: ')
            if not snack_id.isdigit():
                raise Error_de_id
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
        print(f"Snack comprado: {snack['nombre']} - Precio: ${snack['precio']:.2f}")


def mostrar_ticket():

    pass


agrego_snack()
comprar_snacks()
#mostrar_snacks()


