texto= input("Cadena: ")
car_viejo= input("Caracter a reemplazar: ")
car_nuevo= input("Caracter nuevo: ")

if len(car_viejo) != 1 or len(car_nuevo) != 1:
    print("Debe ingresar un solo caracter")
else:
    texto_mod, num = remplazar_manual(texto, car_viejo, car_nuevo)
    texto_mod2 = texto.replace(car_viejo, car_nuevo)
    print("Manual: ", texto_mod, "| reemplazos: ", num)
    print("Con replace: ", texto_mod2)
    if texto_mod == texto_mod2:
        print("Correcto")