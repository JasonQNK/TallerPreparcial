#Clinica Michin Sanito
#Necesito un software 
#en python que permita 
#-autenticacion de usuarios (3 intentos permitidos)
#-registro de pacientes (id, nombre, raza, edad, diagnostico, costo servicio)

from funcionUno import validar_credenciales
from funcionDos import crear_paciente
from funcionTres import clasificar_costo

print("Bienvenido a la Clinica Michin Sanito")
print("****************************************")

nombre = input("Ingrese su nombre de usuario: ")
contraseña = input("Ingrese su contraseña: ")
resultado = validar_credenciales(3, nombre, contraseña)

if (resultado==True):
    id = int(input("Ingrese el ID del paciente: "))
    nombres = input("Ingrese el nombre de la mascota: ")
    raza = input("Ingrese la raza de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    diagnostico = input("Ingrese el diagnostico de la mascota: ")
    costo_servicio = int(input("Ingrese el costo del servicio: "))

    paciente = crear_paciente(id, nombres, raza, edad, diagnostico, costo_servicio)
    
    clasificacion = clasificar_costo(costo_servicio)
    print(f"Tu costo fue de {costo_servicio} y se clasifica como: {clasificacion}")