
finCup = False
finRes = False
finCancel = False
finHist = False
finMenu = False

totalCup = 75
vecesPC = 0
vecesCC = 0
hist = 0

print("¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!")

while finMenu == False:
    print(
    """
    *** MENU PRINCIPAL ***
    1.- Cupos disponibles.
    2.- Realizar reserva.
    3.- Cancelar reserva.
    4.- Historial de reservas.
    5.- Salir 
    """)
    try:
        select = int(input("Seleccione una opcion "))
        if select <= 0 or select >= 6: #Antes al momento de seleccionar 0 no enviaba mensaje por estar fuera de rango / arreglo agregando un "=" para que asi funcione de igual manera con el 0
            print("Opcion fuera del rango!!")
    except:
        print("Se esperaba un N°!")
    else:
        if select == 1:
            finCup = False
            while finCup == False:
                print(f"Cantidad de cupos disponibles actualmente: {totalCup}")
                try:
                    exitCup = input("Desea salir del apartado?(S/N): ").upper()
                except:
                    print("Se esperaba una respuesta valida!(S/N)")
                else:
                    if exitCup == "S":
                        finCup = True
                        select = 0
                    elif exitCup == "N":
                        print("")
                    else:
                        print("Se esperaba una S o una N!")
        elif select == 2:
            finRes = False
            while finRes == False:
                
                if totalCup == 0:
                    print("No puede seguir reservando cupos!")
                    finRes = True 
                    # La variable se estaba comparando en vez de transformarse haciendo que se repita infinitamente el print si ya habian 75 cupos reservados 
                    # se quito el segundo "=" para que transforme la variable en vez de compararla
                else:
                    print(f"Cupos actuales: {totalCup}")
                    try:
                        cuposPed = int(input("Ingrese la cantidad de cupos a reservar--> "))
                    except:
                        print("Se esperaba un N°!")
                    else:
                        if cuposPed <= 0:
                            print("No puede pedir una cantidad menor o igual a 0!!")
                        elif cuposPed > totalCup:
                            print("Los cupos a reservar no pueden ser mayores a los cupos actuales!")
                        elif cuposPed <= totalCup:
                            totalCup -= cuposPed
                            hist += cuposPed
                            vecesPC += 1
                            finRes = True
                            print("Cupos reservados con exito")
                            select = 0
        elif select == 3:
            finCancel = False
            while finCancel == False:
                if totalCup == 75:
                    print("No puede cancelar cupos todavia!")
                    finCancel = True
                else:

                    try:
                        cancel = int(input("Cuantos cupos desea cancelar? "))
                    except:
                        print("Se esperaba un N°!!")
                    else:
                        if cancel <= 0:
                         print("No puede cancelar CERO Cupos o menos!")
                        
                        elif cancel > hist:
                            print("No puede superar la cantidad actual de cupos utilizados!!")
                        elif cancel <= hist: #pequeno error que antes no estaba el signo "=" haciendo que no se pueda cancelar la misma cantidad que la que deberia estar en hist 
                            totalCup += cancel
                            hist -= cancel
                            finCancel = True
                            vecesCC += 1
                            print("Cancelacion exitosa! ")
                            select = 0
        elif select == 4:
            finHist = False
            while finHist == False:
                print(f"Cantidad de reservas realizadas: {hist}")
                print(f"Veces que se reservaron cupos: {vecesPC}")
                print(f"Veces que se Cancelaron cupos: {vecesCC}")
                try:
                    exitH = input("Desea salir del apartado?(S/N)--> ").upper()
                except:
                    print("Ingrese una respuesta valida!!")
                else:
                    if exitH == "N":
                        print("")
                    elif exitH == "S":
                        print("Saliendo...")
                        finHist = True
                        select = 0
                    else:
                        print("Se esperaba una S o N!")
        elif select == 5:
            print("Gracias por utilizar nuestro software, hasta la próxima")
            finMenu = True              

