def validar_nombre():
    while True:
        nombre = input("Ingrese el nombre completo del empleado: ").strip()
        if nombre != "":
            return nombre
        print("Error: El nombre no puede estar vacío ni ser solo espacios.")

def validar_edad():
    while True:
        try:
            edad = int(input("Ingrese la edad del empleado: "))
            if edad > 0:
                return edad
            print("Error: La edad debe ser mayor que cero.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

def validar_salario():
    while True:
        try:
            salario = float(input("Ingrese el salario mensual del empleado: "))
            if salario > 0:
                return salario
            print("Error: El salario debe ser mayor que cero.")
        except ValueError:
            print("Error: Debe ingresar un número decimal válido.")

def mostrar_menu():
    print("\n========= MENÚ PRINCIPAL =========")
    print("1. Agregar empleado")
    print("2. Buscar empleado")
    print("3. Eliminar empleado")
    print("4. Actualizar estado")
    print("5. Mostrar empleados")
    print("6. Salir")
    print("==================================")

def solicitar_opcion():
    try:
        return int(input("Seleccione una opción: "))
    except ValueError:
        return 0

def agregar_empleado(lista_empleados):
    print("\n--- Registrar Nuevo Empleado ---")
    nombre = validar_nombre()
    edad = validar_edad()
    salario = validar_salario()
    
    nuevo_empleado = {
        "nombre": nombre,
        "edad": edad,
        "salario": salario,
        "activo": False
    }
    lista_empleados.append(nuevo_empleado)
    print(f"¡Empleado '{nombre}' registrado exitosamente!")

def buscar_empleado(lista_empleados, nombre_buscar):
    for i in range(len(lista_empleados)):
        if lista_empleados[i]["nombre"].lower() == nombre_buscar.lower():
            return i
    return -1

def actualizar_estado(lista_empleados):
    for empleado in lista_empleados:
        if empleado["edad"] >= 18:
            empleado["activo"] = True
        else:
            empleado["activo"] = False

def mostrar_empleados(lista_empleados):
    actualizar_estado(lista_empleados)
    print("\n=== LISTA DE EMPLEADOS ===")
    if len(lista_empleados) == 0:
        print("No hay empleados registrados.")
        return
        
    for empleado in lista_empleados:
        estado_texto = "ACTIVO" if empleado["activo"] else "INACTIVO"
        print(f"Nombre: {empleado['nombre']}")
        print(f"Edad: {empleado['edad']}")
        print(f"Salario: {empleado['salario']}")
        print(f"Estado: {estado_texto}")
        print("**************************************************")

def main():
    empleados = []
    while True:
        mostrar_menu()
        opcion = solicitar_opcion()
        
        if opcion == 1:
            agregar_empleado(empleados)
        elif opcion == 2:
            print("\n--- Buscar Empleado ---")
            nombre_b = input("Ingrese el nombre a buscar: ").strip()
            posicion = buscar_empleado(empleados, nombre_b)
            if posicion != -1:
                emp = empleados[posicion]
                estado_texto = "ACTIVO" if emp["activo"] else "INACTIVO"
                print(f"\nEmpleado encontrado en posición {posicion}:")
                print(f"Nombre: {emp['nombre']}\nEdad: {emp['edad']}\nSalario: {emp['salario']}\nEstado: {estado_texto}")
            else:
                print(f"El empleado '{nombre_b}' no se encuentra registrado.")
        elif opcion == 3:
            print("\n--- Eliminar Empleado ---")
            nombre_e = input("Ingrese el nombre a eliminar: ").strip()
            posicion = buscar_empleado(empleados, nombre_e)
            if posicion != -1:
                empleado_eliminado = empleados.pop(posicion)
                print(f"¡El empleado '{empleado_eliminado['nombre']}' ha sido eliminado!")
            else:
                print(f"El empleado '{nombre_e}' no se encuentra registrado.")
        elif opcion == 4:
            actualizar_estado(empleados)
            print("\nEstados actualizados correctamente.")
        elif opcion == 5:
            mostrar_empleados(empleados)
        elif opcion == 6:
            print('\n"Gracias por usar el sistema. Vuelva Pronto"')
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    main()