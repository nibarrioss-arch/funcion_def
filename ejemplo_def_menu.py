#7 Función para menú:
def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. ver productos")
    print("2. Agregar producto")
    print("3. Salir")

def ver_productos():
    print("Lista de productos: []")

def agregar_productos():
    nombre = input("Nombre del producto: ")
    print(f"{nombre} agregado correctamente! ")

def ejecutar_menu():
    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ")
        if opcion=="1":
            ver_productos()
        elif opcion=="2":
            agregar_productos()
        elif opcion=="3":
            print("Hasta Pronto!")
            break
        else:
            print("Opción Incorrecta!")

ejecutar_menu()

