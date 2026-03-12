cafe = 4000
capuchino = 7000
pastel = 6000

total_dia = 0
seguir = True
while seguir:
    print("---Nuevo producto---")
    producto = input('¿Que deseas? (cafe, capuchino, pastel) o escriba "salir": ')
 
    if producto == "salir":
     seguir = False 

    if producto == "cafe":
        cantidad = int(input("¿Cuantos cafes? "))
        total = cafe * cantidad 

    elif producto == "capuchino":
        cantidad = int(input("¿Cuantos capuchinos?"))
        total= capuchino * cantidad 

    elif producto == "pastel":
        cantidad = int(input("¿Cuantos pasteles?"))
        total= pastel * cantidad

    else:
        print("Producto no valido ")   
        

    if total > 20000:
        descuento = total * 0.10
        total = total - descuento
        print(f"Tu compra supera $20.000. Aplicas para un descuento aplicado de: ${descuento:0f}")

    print(f"Total del cliente: ${total:.0f}")
    total_dia += total

print(f"\n ==== TOTAL DEL DIA: ${total_dia:.0f} ====")