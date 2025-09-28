import math

class Form:
    def calcular_area(self):
        pass

class Rectangulo(Form):
    def init (self, ancho, alto):
        self.ancho = ancho 
        self.alto = alto
    def calcular_area(self):
        return self.ancho * self.ancho

class Circulo(Form):
    def init (self, radio):
        self.radio = radio 
    def calcular_area(self):
        return math.pi * self.radio **2

class Triangulo(Form):
    def init (self, base, altura):
        self.base = base
        self.altura = altura
    def calcular_area(self):
        return (self.base * self.altura)/2

class CalculadoraArea:
    def procesar_figuras(self, Forms):
        for Form in Forms:
            print(f"Area: {Form.calcular_area()}")


