
class Documento:
    
    def __init__(self):
        self.__cpf = None
        
    def setCpf(self, cpf):
        self.__cpf = cpf  
        
    def getCpf(self):
        return self.__cpf
    
    def listarCpf(self):
        print(f'CPF: {self.getCpf()}')  

