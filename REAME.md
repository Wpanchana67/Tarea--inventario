# Sistema Avanzado de Gestión de Inventario

## Estructura de POO
- **Clase Producto**: Define los atributos básicos (ID, Nombre, Cantidad, Precio) usando encapsulamiento.
- **Clase Inventario**: Gestiona la lógica de negocio.

## Uso de Colecciones
- Se utilizó un **Diccionario (`dict`)** para almacenar los productos. 
- **Razón**: Permite búsquedas instantáneas mediante el ID del producto (O(1)), lo cual es más eficiente que una lista para inventarios grandes.

## Persistencia de Datos
- Se implementó mediante el módulo `json`. 
- **Guardado**: Serializa el diccionario de objetos a un archivo `.json`.
- **Carga**: Deserializa el archivo al iniciar el programa para recuperar los datos.