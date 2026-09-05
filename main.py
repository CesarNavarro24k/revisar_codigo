#Puedes colocar informacion  de lo que es este codigo antes de que procedan con la instruccion
attemps = 0
saldo = 2000 
while attemps < 3:  
    user = input("Ingresa tu nombre de usuario: ")
    password = input("Ingresa tu contraseña: ")
    if user == "user1" and password == "password1":
        print("Has iniciado sesión correctamente")
        while True: 
            print("\n--- MENÚ DE OPCIONES ---")
            print("1. Depositar dinero")
            print("2. Retirar dinero")
            print("3. Ver saldo")
            print("4. Transferir dinero")
            print("5. Salir")
            opcion = input("Elige una opción: ")
            #Establezca un limite del dinero que tengas y de cuanto puedes retirar
            if opcion == "1":
                deposito = float(input("¿Cuánto deseas depositar?: "))
                saldo += deposito
                print(f"Depósito exitoso. Nuevo saldo: ${saldo:.2f}")
            elif opcion == "2":
                retiro = float(input("¿Cuánto deseas retirar?: "))
                if retiro <= saldo:
                    saldo -= retiro
                    print(f"Retiro exitoso. Nuevo saldo: ${saldo:.2f}")
                else:
                    print("Fondos insuficientes.")
            elif opcion == "3":
                print(f"Tu saldo actual es: ${saldo:.2f}")
            elif opcion == "4":
                transferencia = float(input("¿Cuánto deseas transferir?: "))
                if transferencia <= saldo:
                    cuenta = input("Ingresa el número de cuenta: ")
                    saldo -= transferencia
                    print(f"Transferencia exitosa de ${transferencia:.2f} a la cuenta {cuenta}")
                else:
                    print("Fondos insuficientes.")
            #
            elif opcion == "5":
                print("Sesión cerrada. ¡Gracias por usar nuestro banco!")
                break
            else:
                print("Opción inválida, por favor elige una opción válida.")
        break
    else:
        attemps += 1
        if attemps < 3:
            print(f"Credenciales incorrectas. Intento {attemps} de 3.")
        else:
            print("Has superado el número máximo de intentos. Tu cuenta ha sido bloqueada.")
