
name = ""
flys = 0

totalCG = 0
totalC = 0

validN = False

while validN == False:
    try:
        cantflys = int(input("Cuantos pilotos se van a registrar? "))
    except:
        print("Se esperaba un N°")        
    else:
        if cantflys <= 0:
            print("La cantidad no puede ser menor a 0!")
        else:
            print("¡Número inválido! Ingresa un entero positivo para continuar el entrenamiento.")
            validN = True
            #Al momento de ingresar cuantos pilotos se registraran si el N° era menor a 0 no regresaba a preguntar la cantidad de pilotos a registrar (arreglado moviendo la variable a un while)

    while flys < cantflys:
        try:
            name = input(f"Ingrese el nombre cosmico del piloto N°{flys+1} ")
        except:
            print("Se esperaba un texto!")
        else:

            if len(name) != 6:
                print("El nombre debe tener al menos 6 caracteres!!")
            else:
                espace = False
                for aux in name:
                    if aux == " ":
                        espace = True
                if espace == True:
                    print("El nombre no puede tener espacios!")
                else:
                    try:
                        clas = int(input("ingrese el nivel del piloto "))
                    except:
                        print("Se esperaba un N°!")
                    else:
                        if clas < 0:
                            print("El nivel no puede ser menor o 0!")
                        elif clas <= 40:
                            totalC += 1
                            print("Recibido!")
                            flys += 1
                        elif clas > 40:
                            totalCG += 1
                            print("Recibido!")
                            flys += 1

print(f"¡La flota estelar cuenta con {totalCG} Comandantes Galácticos y {totalC} Cadetes Estelares!")
