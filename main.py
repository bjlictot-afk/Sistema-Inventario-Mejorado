# Programa principal
# Implementa el menú interactivo en consola
# Incluye validación de entradas y manejo de excepciones

from modelos.producto import Producto
from servicios.inventario import Inventario


def menu():
    print("\n===== SISTEMA DE GESTIÓN DE INVENTARIOS =====")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Listar inventario")
    print("6. Salir")


def main():
    # Se crea el inventario y automáticamente carga el archivo
    inventario = Inventario()
    print("Sistema iniciado correctamente.")

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        # Validación básica del menú
        if opcion not in ["1", "2", "3", "4", "5", "6"]:
            print("Opción no válida. Intente nuevamente.")
            continue

        # ==============================
        # AÑADIR PRODUCTO
        # ==============================
        if opcion == "1":
            try:
                id_producto = int(input("ID: "))
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))

                producto = Producto(id_producto, nombre, cantidad, precio)
                inventario.añadir_producto(producto)

            except ValueError:
                print("Error: Datos inválidos. Verifique que cantidad y precio sean numéricos.")

        # ==============================
        # ELIMINAR PRODUCTO
        # ==============================
        elif opcion == "2":
            try:
                id_producto = int(input("Ingrese el ID a eliminar: "))
                inventario.eliminar_producto(id_producto)
            except ValueError:
                print("Error: ID inválido.")

        # ==============================
        # ACTUALIZAR PRODUCTO
        # ==============================
        elif opcion == "3":
            try:
                id_producto = int(input("ID del producto a actualizar: "))
                cantidad = input("Nueva cantidad (Enter para omitir): ")
                precio = input("Nuevo precio (Enter para omitir): ")

                nueva_cantidad = int(cantidad) if cantidad else None
                nuevo_precio = float(precio) if precio else None

                inventario.actualizar_producto(id_producto, nueva_cantidad, nuevo_precio)

            except ValueError:
                print("Error: Datos inválidos.")

        # ==============================
        # BUSCAR PRODUCTO
        # ==============================
        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            resultados = inventario.buscar_producto(nombre)

            if resultados:
                print("\nResultados encontrados:")
                for p in resultados:
                    print(p)
            else:
                print("No se encontraron productos.")

        # ==============================
        # MOSTRAR INVENTARIO
        # ==============================
        elif opcion == "5":
            inventario.mostrar_inventario()

        # ==============================
        # SALIR
        # ==============================
        elif opcion == "6":
            print("Saliendo del sistema...")
            break


if __name__ == "__main__":
    main()