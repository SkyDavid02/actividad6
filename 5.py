class Operaciones:
    # a. Cargar valores por teclado
    def __init__(self):
        self.num1 = int(input("Ingrese primer número: "))
        self.num2 = int(input("Ingrese segundo número: "))

    # b. Métodos de operaciones
    def suma(self):
        return self.num1 + self.num2

    def resta(self):
        return self.num1 - self.num2

    def multiplicacion(self):
        return self.num1 * self.num2

    def division(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Error: No se puede dividir entre cero"

    # c. Imprimir resultados
    def imprimir_resultados(self):
        print("Suma:", self.suma())
        print("Resta:", self.resta())
        print("Multiplicación:", self.multiplicacion())
        print("División:", self.division())


# Ejemplo de uso
operacion1 = Operaciones()
operacion1.imprimir_resultados()