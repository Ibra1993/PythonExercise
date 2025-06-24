
from Pessoa import Pessoa
from Documento import Documento

if __name__=='__main__':
    
    doc1 = Documento()
    pessoa1 = Pessoa()
    
    
    pessoa1.setNome("Ibra Có")
    doc1.setCpf("707.890.768-00")
    
    pessoa1.setDocumento(doc1)
    
    print("========= Dados da pessoa ===== \n")
    pessoa1.listarPessoaDocumento()
    
    
    print("============ Dados da classe Documento ===========\n")
    doc1.listarCpf()
    
    