class GestorEmpleados:

    def __init__(self):
        self.empleados = []

    # Guarda empleados
    def agregar_empleado(self, nombre, salario):
        self.empleados.append({
            "nombre": nombre,
            "salario": salario
        })

    # Calcula salarios
    def calcular_nomina(self):
        total = 0

        for empleado in self.empleados:
            total += empleado["salario"]

        print(f"Total a pagar: {total}")

    # Genera reporte por consola
    def generar_reporte(self):

        print("\n--- REPORTE DE EMPLEADOS ---")

        for empleado in self.empleados:
            print(
                f'Empleado: {empleado["nombre"]} - '
                f'Salario: {empleado["salario"]}'
            )

    # Envía emails
    def enviar_email(self, mensaje):

        for empleado in self.empleados:
            print(
                f'Enviando email a {empleado["nombre"]}: '
                f'{mensaje}'
            )

    # Simula guardar en base de datos
    def guardar_en_base_de_datos(self):
        print("\nConectando a MySQL...")
        print("Guardando empleados...")


gestor = GestorEmpleados()

gestor.agregar_empleado("Ana", 1200)
gestor.agregar_empleado("Luis", 1500)

gestor.calcular_nomina()

gestor.generar_reporte()

gestor.enviar_email("El pago fue realizado")

gestor.guardar_en_base_de_datos()