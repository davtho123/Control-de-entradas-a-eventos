#Inicio del programa
 
 


#Titulo del programa
print("\nPRODUCCIONES DE EVENTOS SUPER Q")
print("======================================")
print("Control de entrada al evento\n")


#Definición de varibles
preciojovenes=10
precioadultos=20
capacidad=0
totaljovenes=0
totaladultos=0
totalpersonas=0
continuar="N"
NO=0
edad=0
recaudacionJo=0
recaudacionadu=0
asistotal=0

#Captura de valores

capacidad=int(input("\nIntroduzca la capacidad de personas que entraran al evento: "))

while continuar == "N" and NO < capacidad:
    NO += 1
    edad= float(input(f"Introduzca la edad del asistente NO.{NO}: "))
    if edad < 18:
        totaljovenes +=1
        recaudacionJo += preciojovenes
    else:
        totaladultos +=1
        recaudacionadu += precioadultos
    asistotal= totaljovenes + totaladultos
    print("\nReporte de Asitencia al Evento")
    print("--------------------------------------\n")
    print(f"asistencia de Jovenes: {totaljovenes}personas")
    print(f"Recaudacion de entradas para jovenes: B/.{recaudacionJo:.2f}")
    print(f"Asitencia de Adultos: {totaladultos}personas")
    print(f"Recaudacion de entradas para jovenes: B/.{recaudacionadu:.2f}\n")
    print(f"Asitencia total del evento: {asistotal}personas")
    print(f"Recaudacin Total del Evento: B/.{recaudacionadu + recaudacionJo:.2f}")
    print("-----------------------------------------------------------------")
    continuar= input("Desea Finalizar el proceso de Entrada al Evento?(S/N): ").upper()


print("PROCESO FINALIZADO")




        

    


