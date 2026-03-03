class Carro():
    def __init__(self, cor, modelo, ano):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
    def acelerar(self):
        return f"({self.modelo} está acelerando)"
    
    def frear(self):
        return f"({self.modelo} está freando)"
    
Carro1 = Carro("azul", "kwid", "2016")

Carro2 = Carro("amarelo", "CRV", "2018")

Carro3 = Carro("prata", "mustang", "2009")

print(Carro1.acelerar())

print(Carro2.acelerar())

print(Carro3.acelerar())

print(Carro1.frear())

print(Carro2.frear())

print(Carro3.frear())