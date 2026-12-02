#Tarea Semana 2 - Programación Orientada a Objetos
#Clase Automovil

class Automovil:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = 0

    def acelerar(self, cantidad):
        self.velocidad = self.velocidad + cantidad
        print("El", self.marca, self.modelo, "va a", self.velocidad, "km/h")

    def frenar(self, cantidad):
        self.velocidad = self.velocidad - cantidad
        if self.velocidad < 0:
            self.velocidad = 0
        print("El", self.marca, self.modelo, "va a", self.velocidad, "km/h")

    def mostrar_datos(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)
        print("Velocidad:", self.velocidad, "km/h")


# creo los objetos
auto1 = Automovil("Toyota", "Corolla", "Rojo")
auto2 = Automovil("Chevrolet", "Spark", "Azul")

# pruebo el primer auto
print("Datos del auto 1")
auto1.mostrar_datos()
auto1.acelerar(60)
auto1.frenar(20)

print()

# pruebo el segundo auto
print("Datos del auto 2")
auto2.mostrar_datos()
auto2.acelerar(40)
auto2.frenar(50)
auto2.mostrar_datos()