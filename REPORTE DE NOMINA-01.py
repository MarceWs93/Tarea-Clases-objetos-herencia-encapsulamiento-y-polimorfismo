# CONCEPTO: CLASE BASE (Abstracción)
# Definimos una clase general que representa la plantilla para todos los empleados.
class Empleado:
    def __init__(self, nombre, salario_base):
        # CONCEPTO: ENCAPSULACIÓN
        # Usamos el prefijo '__' para hacer que los atributos sean privados.
        # Esto impide el acceso directo desde fuera de la clase, protegiendo los datos.
        self.__nombre = nombre
        self.__salario_base = salario_base

    # CONCEPTO: MÉTODOS (Comportamiento)
    # Definimos métodos 'Getter' para acceder a los datos encapsulados de forma segura.
    def obtener_nombre(self):
        return self.__nombre

    def obtener_salario_base(self):
        return self.__salario_base

    # CONCEPTO: POLIMORFISMO (Método base)
    # Este método define un comportamiento estándar que las subclases podrán modificar.
    def calcular_pago(self):
        return self.__salario_base

    def mostrar_detalle(self):
        print(f"Empleado: {self.__nombre} | Salario Base: ${self.__salario_base}")


# CONCEPTO: HERENCIA
# La clase 'Desarrollador' hereda de 'Empleado', adquiriendo todos sus atributos y métodos.
class Desarrollador(Empleado):
    def __init__(self, nombre, salario_base, lenguaje_principal):
        # Llamamos al constructor de la clase padre (Empleado) usando super()
        super().__init__(nombre, salario_base)
        self.lenguaje_principal = lenguaje_principal

    # CONCEPTO: POLIMORFISMO (Sobrescritura de métodos)
    # Redefinimos el método 'calcular_pago' para que se comporte de forma específica
    # para los desarrolladores (incluyendo un bono por lenguaje).
    def calcular_pago(self):
        bono = 500  # Bono fijo para desarrolladores
        return self.obtener_salario_base() + bono

    # Sobrescritura para dar una descripción más específica
    def mostrar_detalle(self):
        print(f"Desarrollador de {self.lenguaje_principal}: {self.obtener_nombre()} "
              f"| Pago Total (con bono): ${self.calcular_pago()}")


# --- DEMOSTRACIÓN DEL FUNCIONAMIENTO ---
if __name__ == "__main__":
    # CONCEPTO: INSTANCIACIÓN
    # Creamos objetos específicos a partir de nuestras clases.
    empleado_generico = Empleado("Lucía Méndez", 1500)
    programador_python = Desarrollador("Roberto Soto", 2500, "Python")

    print("=== Reporte de Nómina ===")

    # Demostración de Polimorfismo en acción:
    # Ambos objetos se tratan como 'Empleado', pero cada uno responde con su propia lógica.
    personal = [empleado_generico, programador_python]

    for persona in personal:
        persona.mostrar_detalle()