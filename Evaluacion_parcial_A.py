import random


def mostrar_menu():
    print("===============")
    print("===============")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("====================")


def opcion_usuario():
    while True:
        try:
            opcion_user = int(input("Por favor estimado usuario, ingrese un número para operar en nuestra plataforma: "))

            if opcion_user >= 1 and opcion_user <= 6:
                return opcion_user
            else:
                print("Error, debe ingresar un número válido, del 1 al 6")
        except ValueError:
            print("Error debe ingresar un número válido, del 1 al 6") 




def validar_nombre(nombre):
    nombre_lim = nombre.strip()
    if nombre_lim == "":
        return False
    else:
        return True


def validar_edad(edad):
    if edad > 0:
        return True
    else:
        return False
    


def validar_nota(nota):
    if nota >= 1.0 and nota <= 7.0:
        return True
    else:
        return False
    



def agregar_estudiante(lista):
    nombre_est = input("Por favor estimado usuario, ingrese el nombre del alumno: ")

    if validar_nombre(nombre_est) == False:
        print("Error, el nombre no debe tener espacios en blanco ni estar vacío")
        return
    
    try:
        edad_user = int(input("Por favor usuario, ingrese la edad del estudiante: "))
    except ValueError:
        print("Error, debe ingresar un número válido, mayor a 0")
        return

    if validar_edad(edad_user) == False:
        print("Error, el número ingresado debe ser mayor a 0")
        return
    
    try: 
        nota_est = float(input("Por favor usuario, ingrese la nota del estudiante, del 1 al 7: "))
    except ValueError:
        print("Error, debe ingresar una nota válida, del 1 al 7")
        return
    
    if validar_nota(nota_est) == False:
        print("Error, debe ingresar un número válido, del 1 al 7")
        return
    
   
   
    Estudiante_i = {}
    Estudiante_i["nombre"] = nombre_est.strip()
    Estudiante_i["edad"] = edad_user 
    Estudiante_i["nota"] = nota_est
    Estudiante_i["aprobado"] = False

    lista.append(Estudiante_i)
    print("Estudiante registrado con éxito.")




def buscar_estudiante(lista, nombre_a_buscar):
   
    for i in range(0, len(lista)):
        estudiante_actual = lista[i]
        
        if estudiante_actual["nombre"] == nombre_a_buscar:
            return i 
            
    return -1




def eliminar_estudiante(lista):
    nombre_eliminar = input("Por favor usuario, ingrese el nombre del estudiante que desea eliminar: ")
    
    posicion = buscar_estudiante(lista, nombre_eliminar)

    if posicion != -1:
        lista.pop(posicion)
        print("El estudiante ha sido eliminado correctamente.")
    else:
        print(f"El estudiante '{nombre_eliminar}' no se encuentra registrado.")




def actualizar_estados(lista):
    for i in range(0, len(lista)):
        estudiante = lista[i]
       
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False





def mostrar_estudiantes(lista):
    actualizar_estados(lista)
    
    if len(lista) == 0:
        print("\nNo hay estudiantes registrados en el sistema.")
        return

    print("\n=== LISTA DE ESTUDIANTES ===")
    for i in range(0, len(lista)):
        estudiante = lista[i]
        
        if estudiante["aprobado"] == True:
            estado_texto = "APROBADO"
        else:
            estado_texto = "REPROBADO"
            
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado_texto}")
        print("********************************************")




def main():
    lista_estudiantes = []
    
    ejecutando = True
    while ejecutando == True:
        mostrar_menu()
        opcion = opcion_usuario() 

        if opcion == 1:
            agregar_estudiante(lista_estudiantes)

        elif opcion == 2:
            nombre_buscar = input("Por favor usuario, ingrese el nombre del estudiante a buscar: ")
            posicion = buscar_estudiante(lista_estudiantes, nombre_buscar)
            
            if posicion != -1:
                alumno = lista_estudiantes[posicion]
                
                if alumno["aprobado"] == True:
                    texto_estado = "APROBADO"
                else:
                    texto_estado = "REPROBADO"
                
                print(f"\n[Estudiante encontrado en la posición: {posicion}]")
                print(f"Nombre: {alumno['nombre']}")
                print(f"Edad: {alumno['edad']}")
                print(f"Nota: {alumno['nota']}")
                print(f"Estado: {texto_estado}")
            else:
                print("Estudiante no encontrado.")

        elif opcion == 3:
            eliminar_estudiante(lista_estudiantes)

        elif opcion == 4:
            actualizar_estados(lista_estudiantes)
            print("Estados de aprobación actualizados para todos los registros.")

        elif opcion == 5:
            mostrar_estudiantes(lista_estudiantes)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            ejecutando = False


if __name__ == "__main__":
    main()

    