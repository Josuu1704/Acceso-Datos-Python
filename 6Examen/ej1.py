def valid_precio(precio_texto):
    try:
        precio = float(precio_texto)
    except ValueError:
        raise ValueError("El precio no puede ser texto.")

    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")

    return precio


def valid_descuento(descuento_texto):
    try:
        descuento = float(descuento_texto)
    except ValueError:
        raise ValueError(" El descuento no puede ser texto.")

    if descuento < 0:
        raise ValueError("El descuento no puede ser negativo.")

    return descuento


def main():
    precio_valido = False
    while not precio_valido:
        try:
            precio = valid_precio(input("Introduce el precio original del producto: "))
            precio_valido = True
        except ValueError as e:
            print(e)

    descuento_valido = False
    while not descuento_valido:
        try:
            descuento = valid_descuento(input("Introduce el descuento del producto: "))
            descuento_valido = True
        except ValueError as e:
            print(e)

    precio_final = precio * (1 - descuento/100)
    print(f"\nPrecio final: {precio_final:.2f} €")
main()
