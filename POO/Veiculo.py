
class Veiculo:
    
    # Lista compartilhada entre todas as instâncias
    veiculos_registrados = []
    
    def movimentar(self):
        
        print('Sou um veículo e me desloco!')
    

    
    def __init__(self):
        
            self.__fabricante = None
            self.__modelo = None
            self.__num_registro = None
            
            Veiculo.veiculos_registrados.append(self)
            
    # Getter
    def getFabricante(self):
        return self.__fabricante
    
    def getModelo(self):
        return self.__modelo
    
    def getRegistro(self):
        return self.__num_registro
    
     # Setter
    def setFabricante(self, fabricante):
      self.__fabricante = fabricante

    def setModelo(self, modelo):
        self.__modelo = modelo    
        
    def setRegistro(self, num_registro):
        self.__num_registro = num_registro    
        
    
    def listarTodos(self):
        
        print("Veículos Registrados: ")
        for i, veiculo in enumerate(Veiculo.veiculos_registrados, start=1):
            print(f"{i}. Veículo: {veiculo.getFabricante()}; Modelo: {veiculo.getModelo()} ; Registro: {veiculo.getRegistro()}")
            

            