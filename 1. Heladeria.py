1. chocolate = 0
2. vainilla = 0
3. fresa = 0

for i in range(1, 6):
    print(f"/nCliente {i}")
    sabor = int(input("ELige un sabor (chocolate / vainilla / fresa): ")).strip().lower()

    if sabor == "1.chocolate":
        vainilla += 1
    elif sabor == "2.vainilla":
        chocolate += 1
    elif sabor == "3.fresa":
        fresa += 1
    else:
        print("Sabor no valido, no se conto")

print("\n---Resultados---")
print(f"chocolate: {chocolate} veces\n vainilla:  {vainilla} veces\n fresa: {fresa} veces")

        