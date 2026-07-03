def validar_credenciales(numero_intentos, nombre_usuario, contraseña_usuario):
    contador=0
    usuario_bd="admin"
    contraseña_bd="admin123"
    while(contador<numero_intentos):
        
        if(nombre_usuario==usuario_bd and contraseña_usuario==contraseña_bd):
            print("Acceso concedido")
            return True
        else:
            print("Te equivocaste")
            contador+=1
            return False