class Cuadrado:
    # a. Inicializar lado
    def __init__(self, lado):
        self.lado = lado

    # b. Calcular perímetro y área
    def calcular(self):
        perimetro = self.lado * 4
        area = self.lado ** 2
        print("Perímetro:", perimetro)
        print("Área:", area)


# Ejemplo de uso
cuadrado1 = Cuadrado(5)
cuadrado1.calcular()