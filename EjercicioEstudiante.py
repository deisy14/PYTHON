nombre=input("Nombre Del Estudiante:")
nota =float(input("Notas 0-100:"))
faltas=int(input("Cantidad De Faltas:"))
Proyecto_final=input("¿Entrego El Proyecto? (True/False): ")=="True"

#Notas
if nota < 0 or nota > 100:
    print("Nota Invalida")

if nota >=90:
    clasificacion="Excelente"
if nota >=80:
    clasificacion="Muy Buena"
if nota >=70:
    clasificacion="Buena"
if nota >=60:
    clasificacion="Regular"
else:
    clasificacion="Reprobado"

#Aprobacion
if faltas > 5:
    aprobado=False
else:
    aprobado=nota >= 70 and faltas <= 3 and Proyecto_final

#Resultado 
Nota_Final="Completado" if aprobado else "Incompleto"

#Reconocimiento
if  nota == 100 and faltas == 0:
    print("RECONOCIMIENTO ESPECIAL POR SU EXCELENTE RENDIEMIENTO ACADEMICO")

print ("Resultado")
print ("Nombre",nombre)
print ("Clasificacion",clasificacion)
print ("Resultado",Nota_Final)
