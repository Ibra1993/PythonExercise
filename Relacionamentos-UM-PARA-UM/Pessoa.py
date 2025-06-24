
from Documento import Documento

class Pessoa:
    
    def __init__(self):
        
        self.__nome = None
        self.__documento = None  # 1:1, ou seja, Relacionamento 1 para 1
        
    def setNome(self, nome):
        self.__nome = nome    
        
    def getNome(self):
        return self.__nome   
    
    def setDocumento(self, documento: Documento):
        self.__documento = documento 
        
    def getDocumento(self):
        return self.__documento
    
    def listarPessoaDocumento(self):
        print(f"Nome: {self.getNome()} - CPF: {self.getDocumento().getCpf()}")
        