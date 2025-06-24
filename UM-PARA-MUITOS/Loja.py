
from Produto import Produto

class Loja:
    
    def __init__(self):
        
        self.__nomeDaLoja = None
        self.__produtos = [] # 1:N — uma loja tem vários produtos
        
        
    def setNomeDaLoja(self, nomedaloja):
        self.__nomeDaLoja = nomedaloja
        
        
    def getNomeDaLoja(self):
        self.__nomeDaLoja
        
    def adicionarProduto(self, produto: Produto):
        
        self.__produtos.append(produto)    
        
    def listarProdutos(self):
        
        print("\n\n")
        
        print(f"Produtos da: ===> {self.__nomeDaLoja}:")   
        for i, p in enumerate(self.__produtos, start=1):
            print(f" {i}. Nome do produto: {p.getNome()}; Código do produto: {p.getCodigo()}.")
            
        print("\n\n")    
            
 
        
    