
class Produto:
    
    def __init__(self):
        self.__nome = None
        self._codigo = None
        
    def setNome(self, nome):
        self.__nome = nome
        
    def setCodigo(self, codigo):
        self.__codigo = codigo     
        
    def getNome(self):
        return self.__nome
    
    def getCodigo(self):
        return self.__codigo  
    
          