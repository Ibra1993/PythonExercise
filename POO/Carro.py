
from Veiculo import Veiculo

class Carro(Veiculo):
    
    carros_registrados = []
    
    def __init__(self):
        
        super().__init__() # Construtor da classe mãe
        self.__pais = None   # Atributo exclusivo de Carro
        Carro.carros_registrados.append(self)
        
    def setPais(self, pais):
        self.__pais = pais
        
    def getPais(self):
        return self.__pais        

    def listarCarrosHeranca(self):
        
        print("Carros registrados:==== HERANÇA ===")
        for i, carro in enumerate(Carro.carros_registrados, start = 1):
            print(f"{i}. Carro: {carro.getFabricante()} - Modelo: {carro.getModelo()} - Registro: {carro.getRegistro()} - País: {carro.getPais()}")
            