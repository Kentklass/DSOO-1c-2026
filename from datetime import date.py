from datetime import date

# --- MODELO DE DATOS ---

class Material:
    def __init__(self, id_material, titulo, autor):
        self.id_material = id_material
        self.titulo = titulo
        self.autor = autor
        self.disponible = True  

    def __str__(self):
        # En lugar de una sola línea, un if-else más largo
        if self.disponible == True:
            estado = "Disponible"
        else:
            estado = "No disponible"
        return "ID: " + str(self.id_material) + " | " + self.titulo + " (" + self.autor + ") - [" + estado + "]"

class Libro(Material):
    def __init__(self, id_material, titulo, autor, isbn):
        super().__init__(id_material, titulo, autor)
        self.isbn = isbn

    def __str__(self):
        # Quité el f-string por concatenación simple
        return "[LIBRO] " + super().__str__() + " | ISBN: " + str(self.isbn)

class Revista(Material):
    def __init__(self, id_material, titulo, autor, nro_edicion):
        super().__init__(id_material, titulo, autor)
        self.nro_edicion = nro_edicion

    def __str__(self):
        return "[REVISTA] " + super().__str__() + " | Edicion: " + str(self.nro_edicion)

class Socio:
    def __init__(self, id_socio, nombre):
        self.id_socio = id_socio
        self.nombre = nombre

    def __str__(self):
        return "Socio #" + str(self.id_socio) + ": " + self.nombre

class Prestamo:
    def __init__(self, socio, material):
        self.socio = socio
        self.material = material
        self.fecha_prestamo = date.today()
        self.activo = True

    def __str__(self):
        return "Prestamo: " + self.material.titulo + " a " + self.socio.nombre + " el " + str(self.fecha_prestamo)

# --- LOGICA ---

class Biblioteca:
    def __init__(self):
        self.materiales = []
        self.socios = []
        self.prestamos = []

    def registrar_material(self, material):
        self.materiales.append(material)

    def registrar_socio(self, socio):
        self.socios.append(socio)

    def buscar_material(self, busqueda):
        # Un novato no usa list comprehensions, usa un for con append
        resultados = []
        for m in self.materiales:
            if busqueda.lower() in m.titulo.lower() or busqueda.lower() in m.autor.lower():
                resultados.append(m)
        return resultados

    def realizar_prestamo(self, id_socio, id_material):
        # Buscar el socio manualmente con un bucle
        socio_encontrado = None
        for s in self.socios:
            if s.id_socio == id_socio:
                socio_encontrado = s
                break
        
        # Buscar el material manualmente
        material_encontrado = None
        for m in self.materiales:
            if m.id_material == id_material:
                material_encontrado = m
                break

        if socio_encontrado != None and material_encontrado != None:
            if material_encontrado.disponible == True:
                material_encontrado.disponible = False
                p = Prestamo(socio_encontrado, material_encontrado)
                self.prestamos.append(p)
                print("Prestamo realizado ok")
            else:
                print("Ese material no esta disponible")
        else:
            print("No se encontro el socio o el material")

    def realizar_devolucion(self, id_material):
        # Bucle manual para encontrar el prestamo activo
        prestamo_para_devolver = None
        for p in self.prestamos:
            if p.material.id_material == id_material and p.activo == True:
                prestamo_para_devolver = p
                break
        
        if prestamo_para_devolver != None:
            prestamo_para_devolver.activo = False
            prestamo_para_devolver.material.disponible = True
            print("Devolucion realizada")
        else:
            print("No hay prestamos para ese ID")

# --- MENU ---

def menu_principal():
    la_biblioteca = Biblioteca()
    
    # Datos de ejemplo
    lib1 = Libro(1, "El Aleph", "J.L. Borges", "978-1")
    la_biblioteca.registrar_material(lib1)
    
    while True:
        print("\n--- MENU DE BIBLIOTECA ---")
        print("1. Agregar Material")
        print("2. Agregar Socio")
        print("3. Buscar")
        print("4. Prestar")
        print("5. Devolver")
        print("6. Ver Prestamos")
        print("7. Ver Disponibles")
        print("0. Salir")
        
        op = input("Elegir opcion: ")

        if op == "1":
            t = input("1: Libro, 2: Revista: ")
            id_m = int(input("ID: "))
            tit = input("Titulo: ")
            aut = input("Autor: ")
            if t == "1":
                isbn = input("ISBN: ")
                la_biblioteca.registrar_material(Libro(id_m, tit, aut, isbn))
            else:
                ed = input("Edicion: ")
                la_biblioteca.registrar_material(Revista(id_m, tit, aut, ed))
        
        elif op == "2":
            ids = int(input("ID Socio: "))
            n = input("Nombre: ")
            la_biblioteca.registrar_socio(Socio(ids, n))

        elif op == "3":
            b = input("Buscar: ")
            res = la_biblioteca.buscar_material(b)
            for x in res:
                print(x)

        elif op == "4":
            id_s = int(input("ID Socio: "))
            id_m = int(input("ID Material: "))
            la_biblioteca.realizar_prestamo(id_s, id_m)

        elif op == "5":
            id_m = int(input("ID Material: "))
            la_biblioteca.realizar_devolucion(id_m)

        elif op == "6":
            for p in la_biblioteca.prestamos:
                if p.activo == True:
                    print(p)

        elif op == "7":
            for m in la_biblioteca.materiales:
                if m.disponible == True:
                    print(m)

        elif op == "0":
            break

menu_principal()