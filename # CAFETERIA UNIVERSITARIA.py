# CAFETERIA UNIVERSITARIA

productos = ["Cafe","Empanada","Sandwich","Jugo","Pan"]
precios = [2000,3000,7000,6000,1000]

print("CAFETERIA UNIVERSITARIA")
print("\nProductos:",productos)
print("Precios:",precios)
print("Cantidad de Productos",len(productos))

precios[1]=3500

productos.append("Arepa con Queso")
precios.append(5000)

print("\nCantidad Productos",len(productos))
print(productos)
print(precios)

print("\nProducto:",productos[-1])
print("Precio:",precios[5])

subtotal = (precios[1] *2) + precios[5] + precios[4]

descuento = subtotal * 0.10
total = subtotal - descuento

print("\nFACTURA")
print("2",productos[1],"precio",precios[1]*2)
print("1",productos[-1],"precio",precios[-1])
print("1",productos[4],"precio",precios[4])
print("El subtotal es:",subtotal)
print("El Descuento es:",descuento)
print("Total a pagar:",total)
