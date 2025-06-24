
n1 = [3,42,89,60,79,9,8,-90,-234]
n2 = [80,5,409,7,6,99,54,200,56]

def getAll_Arrays():
   
    valores = n1 + n2
    
    return valores

def getLastElement():
    
     rece = getAll_Arrays()
    
     ultimo = rece[len(rece)-1]
     
     return ultimo
 
def pegarUltimoElemento():
    
    rece = getAll_Arrays()
    ultimo = rece[-1]
    return ultimo

def getFirst():
    
    primeiro = getAll_Arrays()
    return primeiro[0] 

def ordernado():
    
    lista = sorted(getAll_Arrays())
    return lista

def menorValor():
    
    return min(getAll_Arrays())

def maiorValor():
    
    return max(getAll_Arrays())

def somaTodos():
    return sum(getAll_Arrays())

def inserirElementoNoFinal():
    
    valor = getAll_Arrays()
    valor.append(32)
    
    return valor

def removerNaPosicao():
    
    array = getAll_Arrays()
    busca = int(input("Digite o valor quevocê quer excluir na lista: "))
    
   
            
    for i in array:
        
        if(busca == i):
            print(f'O elemento: {busca} está na lista e será removido em seguida!')
            array.remove(i)
        else:
            print(f'O elemento: {busca} NÃO está na lista!')

def listaVazia():
    
    array = []
    
    for i in range(4):
        
        print(f'Informe o nome das universidades: ')
        unv = input()
        array.append(unv)
        
    array.sort()
    print(array)
        
        