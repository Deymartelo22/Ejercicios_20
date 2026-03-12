
Calificacion1= float(input("ingrese su calificacion de desarrollo : "))
Calificacion2= float(input("ingrese su calificacion de ingles : "))
Calificacion3= float(input("ingrese su calificacion de habilidades : "))

desarrollo40= Calificacion1*0.60
ingles20= Calificacion2*0.20
Habilidades20= Calificacion3*0.20

total=desarrollo40+ingles20+Habilidades20

print("hola estimado estudiante su calificacion es de: ", total )


if total >= 0 and total <= 39:
    print("Resultado: Reprobado")

elif total >= 40 and total <= 69:
    print("Resultado: Debe mejorar")

elif total >= 70 and total <= 99:
    print("Resultado: Aprobado")

else:
    print("Calificacion fuera de rango")
