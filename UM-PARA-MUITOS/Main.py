
from Produto import Produto
from Loja import Loja

if __name__ == '__main__':
    
    
    loja1 = Loja()
    loja1.setNomeDaLoja("Loja Tech")
  
    p1 = Produto()
    p1.setNome("Notebook")
    p1.setCodigo("A123")
    
    p2 = Produto()
    p2.setNome("Mouse")
    p2.setCodigo("B345")
    
    p3 = Produto()
    p3.setNome("Monitor")
    p3.setCodigo("M2378g")

    # Adicionar produtos na loja
    loja1.adicionarProduto(p1)
    loja1.adicionarProduto(p2)
    loja1.adicionarProduto(p3)

    # Listar os produtos da loja
    loja1.listarProdutos()
    
    