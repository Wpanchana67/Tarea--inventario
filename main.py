import json


class Producto:
    def __init__(self, id_prod, nombre, cantidad, precio):
        self.__id = id_prod  # Atributo privado
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # Getters y Setters
    def get_id(self): return self.__id

    def get_nombre(self): return self.__nombre

    def get_cantidad(self): return self.__cantidad

    def get_precio(self): return self.__precio

    def set_cantidad(self, nueva_cant): self.__cantidad = nueva_cant

    def set_precio(self, nuevo_precio): self.__precio = nuevo_precio

    def to_dict(self):
        return {"id": self.__id, "nombre": self.__nombre, "cantidad": self.__cantidad, "precio": self.__precio}

    def __str__(self):
        return f"ID: {self.__id} | Nombre: {self.__nombre} | Cant: {self.__cantidad} | Precio: ${self.__precio}"


class Inventario:
    def __init__(self):
        self.productos = {}  # Usamos un diccionario para optimizar búsquedas por ID
        self.archivo = "inventario.json"
        self.cargar_desde_archivo()

    def añadir_producto(self, producto):
        if producto.get_id() in self.productos:
            print("Error: El ID ya existe.")
        else:
            self.productos[producto.get_id()] = producto
            self.guardar_en_archivo()
            print("Producto añadido con éxito.")

    def eliminar_producto(self, id_prod):
        if id_prod in self.productos:
            del self.productos[id_prod]
            self.guardar_en_archivo()
            print("Producto eliminado.")
        else:
            print("Error: Producto no encontrado.")

    def actualizar_producto(self, id_prod, cantidad=None, precio=None):
        if id_prod in self.productos:
            if cantidad is not None: self.productos[id_prod].set_cantidad(cantidad)
            if precio is not None: self.productos[id_prod].set_precio(precio)
            self.guardar_en_archivo()
            print("Producto actualizado.")
        else:
            print("Error: ID no encontrado.")

    def buscar_por_nombre(self, nombre):
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.get_nombre().lower()]
        if encontrados:
            for p in encontrados: print(p)
        else:
            print("No se encontraron coincidencias.")

    def mostrar_todos(self):
        if not self.productos:
            print("El inventario está vacío.")
        for p in self.productos.values():
            print(p)

    # Persistencia de Datos
    def guardar_en_archivo(self):
        with open(self.archivo, 'w') as f:
            data = {id_p: p.to_dict() for id_p, p in self.productos.items()}
            json.dump(data, f, indent=4)

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo, 'r') as f:
                data = json.load(f)
                for item in data.values():
                    p = Producto(item['id'], item['nombre'], item['cantidad'], item['precio'])
                    self.productos[p.get_id()] = p
        except FileNotFoundError:
            self.productos = {}


# --- Interfaz de Usuario ---
def menu():
    mi_inventario = Inventario()
    while True:
        print("\n--- SISTEMA DE GESTIÓN DE INVENTARIO ---")
        print("1. Añadir Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Buscar por Nombre")
        print("5. Mostrar Todo")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_p = input("ID único: ")
            nom = input("Nombre: ")
            cant = int(input("Cantidad: "))
            pre = float(input("Precio: "))
            mi_inventario.añadir_producto(Producto(id_p, nom, cant, pre))
        elif opcion == "2":
            id_p = input("ID del producto a eliminar: ")
            mi_inventario.eliminar_producto(id_p)
        elif opcion == "3":
            id_p = input("ID del producto: ")
            print("Deje en blanco si no desea cambiar el valor.")
            c = input("Nueva cantidad: ")
            p = input("Nuevo precio: ")
            mi_inventario.actualizar_producto(id_p, int(c) if c else None, float(p) if p else None)
        elif opcion == "4":
            nom = input("Nombre a buscar: ")
            mi_inventario.buscar_por_nombre(nom)
        elif opcion == "5":
            mi_inventario.mostrar_todos()
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()