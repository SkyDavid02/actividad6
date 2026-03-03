class Punto:
    # a. Inicializar x e y
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # b. Determinar cuadrante
    def cuadrante(self):
        if self.x > 0 and self.y > 0:
            print("Primer cuadrante")
        elif self.x < 0 and self.y > 0:
            print("Segundo cuadrante")
        elif self.x < 0 and self.y < 0:
            print("Tercer cuadrante")
        elif self.x > 0 and self.y < 0:
            print("Cuarto cuadrante")
        elif self.x == 0 and self.y == 0:
            print("Está en el origen")
        else:
            print("Está sobre un eje")


# Ejemplo de uso
punto1 = Punto(-3, 4)
punto1.cuadrante()