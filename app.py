class Veiculo:
    def __init__(self):
        pass
    def movimentar(self):
        print("Veículo está em movimento!")
    
class Carro(Veiculo):
    def __init__(self):
        pass
    def movimentar(self):
        print("Carro está dirigindo!")
    
class Moto(Veiculo):
    def __init__(self):
        pass
    def movimentar(self):
        print("Moto está acelerando!")
    
objetos = [Carro(), Moto(), Veiculo()]

for objeto in objetos:
    objeto.movimentar()