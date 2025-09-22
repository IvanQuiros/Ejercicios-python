def descuento_aplicado(precio, descuento):
    """
    Calcula el precio final después de aplicar un descuento.

    :para precio: Precio original del producto.
    :para descuento: Descuento a aplicar (en porcentaje).
    :return: Precio final después del descuento.
    """
    return precio * (1 - descuento / 100)

def precio_con_iva(precio, iva):
    """
    Calcula el precio final después de aplicar el IVA.

    :para precio: Precio del producto antes del IVA.
    :para iva: IVA a aplicar (en porcentaje).
    :return: Precio final después del IVA.
    """ 
    return precio * (1 + iva / 100)

def precio_cesta(productos, descuentos, iva):
    """
    Calcula el precio total de una cesta de productos después de aplicar descuentos e IVA.

    :para productos: Lista de precios de los productos.
    :para descuentos: Lista de descuentos correspondientes a cada producto (en porcentaje).
    :para iva: IVA a aplicar (en porcentaje).
    :return: Precio total de la cesta después de descuentos e IVA.
    """
    total = 0
    for precio, descuento in zip(productos, descuentos):
        total += descuento_aplicado(precio, descuento)
    total = precio_con_iva(total, iva)
    return total

print('El precio con el descuento aplicado es:', descuento_aplicado(100, 15))
print('El precio con el IVA aplicado es:', precio_con_iva(100, 21))