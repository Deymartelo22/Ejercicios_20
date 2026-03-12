jugo = 5000
te = 3500
cafe = 4000

bebida = input("¿Que bebida deseas? (jugo, te, cafe): ").strip().lower()
cantidad = int(input("¿Cuantas unidades deseas? "))

if bebida == "jugo":
    total = jugo * cantidad 
    print(f"Total a pagar: {total}")
elif bebida == "te":
    total = te * cantidad
    print(f"Total a pagar: {total}")
elif bebida == "cafe":
    total = cafe * cantidad
    print(f"Total a pagar: {total}")
else:
    print("Esa bebida no esta en el menu")
