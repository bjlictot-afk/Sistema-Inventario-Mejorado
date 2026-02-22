# Clase Inventario
# Gestiona las operaciones sobre los productos
# Ahora incluye almacenamiento en archivo y manejo de excepciones

from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []  # Lista principal
        self.archivo = "inventario.txt"
        self.cargar_desde_archivo()  # Cargar datos al iniciar

    # ==============================
    # MÉTODOS DE ARCHIVO
    # ==============================

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as archivo:
                for p in self.productos:
                    linea = f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n"
                    archivo.write(linea)
            print(" Inventario guardado correctamente en archivo.")
        except PermissionError:
            print(" Error: No se tienen permisos para escribir en el archivo.")
        except Exception as e:
            print(f" Error inesperado al guardar: {e}")

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo, "r") as archivo:
                for linea in archivo:
                    datos = linea.strip().split(",")

                    if len(datos) != 4:
                        print(" Advertencia: Línea corrupta en el archivo.")
                        continue

                    id_producto = int(datos[0])
                    nombre = datos[1]
                    cantidad = int(datos[2])
                    precio = float(datos[3])

                    producto = Producto(id_producto, nombre, cantidad, precio)
                    self.productos.append(producto)

            print(" Inventario cargado correctamente.")
        except FileNotFoundError:
            print(" Archivo no encontrado. Se creará uno nuevo.")
            open(self.archivo, "w").close()
        except ValueError:
            print(" Error: El archivo contiene datos inválidos.")
        except Exception as e:
            print(f" Error inesperado al cargar: {e}")

    # ==============================
    # MÉTODOS PRINCIPALES
    # ==============================

    def añadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print(" Error: El ID ya existe.")
                return
        self.productos.append(producto)
        self.guardar_en_archivo()
        print(" Producto añadido correctamente.")

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                self.guardar_en_archivo()
                print(" Producto eliminado.")
                return
        print(" Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                self.guardar_en_archivo()
                print(" Producto actualizado.")
                return
        print(" Producto no encontrado.")

    def buscar_producto(self, nombre):
        resultados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def mostrar_inventario(self):
        if not self.productos:
            print(" Inventario vacío.")
        else:
            for p in self.productos:
                print(p)