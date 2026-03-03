class Alumno:
    # a. Inicializar atributos
    def __init__(self, nombre, calificacion):
        self.nombre = nombre
        self.calificacion = calificacion

    # b. Imprimir atributos
    def imprimir(self):
        print("Nombre:", self.nombre)
        print("Calificación:", self.calificacion)

    # c. Imprimir atributos y si aprobó
    def resultado(self):
        print("Nombre:", self.nombre)
        print("Calificación:", self.calificacion)
        if self.calificacion >= 6:
            print("Estado: Aprobado")
        else:
            print("Estado: Reprobado")


# Ejemplo de uso
alumno1 = Alumno("Juan", 8)
alumno1.imprimir()
alumno1.resultado()