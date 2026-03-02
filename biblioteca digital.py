class Libro:
    """
    Representa un libro en la biblioteca.
    Utiliza una tupla para almacenar título y autor, ya que son inmutables.
    """

    def __init__(self, isbn: str, titulo: str, autor: str, categoria: str):
        self.isbn = isbn
        self.categoria = categoria
        # Tupla inmutable para (Título, Autor)
        self.titulo_autor = (titulo, autor)
        self.disponible = True  # Para controlar si está prestado o no

    def get_titulo(self):
        return self.titulo_autor[0]

    def get_autor(self):
        return self.titulo_autor[1]

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"ISBN: {self.isbn} | Título: {self.get_titulo()} | Autor: {self.get_autor()} | Categoría: {self.categoria} | Estado: {estado}"


class Usuario:
    """
    Representa a un usuario de la biblioteca.
    Utiliza una lista para gestionar los libros actualmente prestados.
    """

    def __init__(self, user_id: str, nombre: str):
        self.user_id = user_id
        self.nombre = nombre
        self.libros_prestados = []  # Lista de objetos Libro

    def prestar_libro(self, libro: Libro):
        """Añade un libro a la lista de préstamos del usuario."""
        self.libros_prestados.append(libro)

    def devolver_libro(self, isbn: str):
        """Elimina un libro de la lista de préstamos usando el ISBN."""
        for libro in self.libros_prestados:
            if libro.isbn == isbn:
                self.libros_prestados.remove(libro)
                return libro
        return None

    def listar_prestamos(self):
        """Devuelve una lista con los títulos de los libros prestados."""
        return [libro.get_titulo() for libro in self.libros_prestados]


class Biblioteca:
    """
    Gestiona la colección de libros, usuarios y operaciones de préstamo.
    - Diccionario para almacenar libros (ISBN -> Objeto Libro).
    - Conjunto para almacenar IDs de usuarios únicos.
    """

    def __init__(self):
        # Diccionario: ISBN (clave) -> Objeto Libro (valor)
        self.catalogo = {}
        # Diccionario para acceder a objetos Usuario rápidamente (ID -> Objeto Usuario)
        self.usuarios = {}
        # Conjunto para garantizar IDs de usuario únicos
        self.ids_registrados = set()

    # --- Gestión de Libros ---
    def agregar_libro(self, libro: Libro):
        if libro.isbn in self.catalogo:
            print(f"Error: Ya existe un libro con ISBN {libro.isbn}.")
        else:
            self.catalogo[libro.isbn] = libro
            print(f"Libro '{libro.get_titulo()}' añadido al catálogo.")

    def eliminar_libro(self, isbn: str):
        if isbn in self.catalogo:
            libro = self.catalogo[isbn]
            if not libro.disponible:
                print(f"Error: No se puede eliminar el libro '{libro.get_titulo()}' porque está prestado.")
            else:
                del self.catalogo[isbn]
                print(f"Libro con ISBN {isbn} eliminado del catálogo.")
        else:
            print(f"Error: Libro con ISBN {isbn} no encontrado.")

    # --- Gestión de Usuarios ---
    def registrar_usuario(self, user_id: str, nombre: str):
        if user_id in self.ids_registrados:
            print(f"Error: El ID de usuario {user_id} ya está registrado.")
        else:
            nuevo_usuario = Usuario(user_id, nombre)
            self.usuarios[user_id] = nuevo_usuario
            self.ids_registrados.add(user_id)
            print(f"Usuario '{nombre}' registrado con ID {user_id}.")

    def dar_baja_usuario(self, user_id: str):
        if user_id not in self.ids_registrados:
            print(f"Error: Usuario con ID {user_id} no encontrado.")
        else:
            usuario = self.usuarios[user_id]
            if usuario.libros_prestados:
                print(f"Error: No se puede dar de baja al usuario. Tiene libros prestados pendientes.")
            else:
                del self.usuarios[user_id]
                self.ids_registrados.remove(user_id)
                print(f"Usuario {user_id} dado de baja.")

    # --- Préstamos y Devoluciones ---
    def prestar_libro(self, user_id: str, isbn: str):
        if user_id not in self.ids_registrados:
            print("Error: Usuario no registrado.")
            return

        if isbn not in self.catalogo:
            print("Error: ISBN de libro no válido.")
            return

        libro = self.catalogo[isbn]
        usuario = self.usuarios[user_id]

        if not libro.disponible:
            print(f"Error: El libro '{libro.get_titulo()}' ya está prestado.")
        else:
            libro.disponible = False
            usuario.prestar_libro(libro)
            print(f"Éxito: '{libro.get_titulo()}' prestado a {usuario.nombre}.")

    def devolver_libro(self, user_id: str, isbn: str):
        if user_id not in self.ids_registrados:
            print("Error: Usuario no registrado.")
            return

        usuario = self.usuarios[user_id]
        libro_devuelto = usuario.devolver_libro(isbn)

        if libro_devuelto:
            libro_devuelto.disponible = True
            print(f"Éxito: '{libro_devuelto.get_titulo()}' devuelto por {usuario.nombre}.")
        else:
            print("Error: El usuario no tiene ese libro prestado.")

    # --- Búsquedas ---
    def buscar_libros(self, criterio: str, valor: str):
        """
        Busca libros por título, autor o categoría.
        criterio: 'titulo', 'autor' o 'categoria'
        """
        resultados = []
        valor_lower = valor.lower()

        for libro in self.catalogo.values():
            coincidencia = False
            if criterio == 'titulo' and valor_lower in libro.get_titulo().lower():
                coincidencia = True
            elif criterio == 'autor' and valor_lower in libro.get_autor().lower():
                coincidencia = True
            elif criterio == 'categoria' and valor_lower in libro.categoria.lower():
                coincidencia = True

            if coincidencia:
                resultados.append(libro)

        return resultados

    def listar_prestamos_usuario(self, user_id: str):
        if user_id not in self.ids_registrados:
            print("Error: Usuario no encontrado.")
            return
        usuario = self.usuarios[user_id]
        print(f"Libros prestados a {usuario.nombre} (ID: {user_id}):")
        if not usuario.libros_prestados:
            print("  (No tiene libros prestados)")
        else:
            for libro in usuario.libros_prestados:
                print(f"  - {libro.get_titulo()} (ISBN: {libro.isbn})")


# ==========================================
# PRUEBA DEL SISTEMA
# ==========================================
if __name__ == "__main__":
    # 1. Crear la Biblioteca
    mi_biblioteca = Biblioteca()
    print("--- Sistema de Biblioteca Inicializado ---")
    print()

    # 2. Añadir libros (Usando tuplas implícitas en los constructores de Libro)
    libro1 = Libro("978-0134685991", "Effective Java", "Joshua Bloch", "Programación")
    libro2 = Libro("978-0201633610", "Design Patterns", "Gang of Four", "Programación")
    libro3 = Libro("978-8466340949", "Cien Años de Soledad", "Gabriel García Márquez", "Ficción")

    mi_biblioteca.agregar_libro(libro1)
    mi_biblioteca.agregar_libro(libro2)
    mi_biblioteca.agregar_libro(libro3)
    print()

    # 3. Registrar usuarios (Usando conjunto para IDs)
    mi_biblioteca.registrar_usuario("U001", "Alice")
    mi_biblioteca.registrar_usuario("U002", "Bob")
    # Intento registrar ID duplicado
    mi_biblioteca.registrar_usuario("U001", "Charlie")
    print()

    # 4. Préstamos
    print("--- Operaciones de Préstamo ---")
    # Alice pide "Effective Java"
    mi_biblioteca.prestar_libro("U001", "978-0134685991")
    # Bob pide "Cien Años de Soledad"
    mi_biblioteca.prestar_libro("U002", "978-8466340949")
    # Bob intenta pedir el mismo libro que ya tiene (o uno prestado) - En este caso "Effective Java"
    mi_biblioteca.prestar_libro("U002", "978-0134685991")
    print()

    # 5. Búsquedas
    print("--- Búsquedas ---")
    print("Buscando libros de 'Programación':")
    resultados = mi_biblioteca.buscar_libros('categoria', 'Programación')
    for l in resultados:
        print(f"  {l}")

    print("\nBuscando libros de 'Bloch':")
    resultados = mi_biblioteca.buscar_libros('autor', 'Bloch')
    for l in resultados:
        print(f"  {l}")
    print()

    # 6. Listar préstamos de usuarios
    print("--- Historial de Préstamos ---")
    mi_biblioteca.listar_prestamos_usuario("U001")  # Alice
    mi_biblioteca.listar_prestamos_usuario("U002")  # Bob
    print()

    # 7. Devoluciones
    print("--- Devoluciones ---")
    mi_biblioteca.devolver_libro("U001", "978-0134685991")
    # Verificar que ahora está disponible
    print(f"¿Effective Java está disponible? {mi_biblioteca.catalogo['978-0134685991'].disponible}")
    print()

    # 8. Intentar eliminar un libro prestado (Debe fallar)
    print("--- Eliminación de Libros ---")
    mi_biblioteca.eliminar_libro("978-0201633610")  # Disponible
    mi_biblioteca.eliminar_libro("978-8466340949")  # Prestado a Bob