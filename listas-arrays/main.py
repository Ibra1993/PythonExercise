
import arrays as arr

if __name__ == '__main__':
    
    arrayRetorno = arr.getAll_Arrays()
    primeiraForma = arr.getLastElement()
    inserido = arr.inserirElementoNoFinal()
    primeiroDaLista = arr.getFirst()
    segundaForma = arr.pegarUltimoElemento()
    ordenado = arr.ordernado()
    maiorValor = arr.maiorValor()
    menorValor = arr.menorValor()
    somaTodos = arr.somaTodos()
    
    
    
    print(f'valores do arry{arrayRetorno}')
    print(f'Primeira forma de pegar ultimo elemento: {primeiraForma}')
    
    print(f'Segunda forma de pegar ultimo elemento: {segundaForma}')
    print(f'O primeo elemento da lista é: {primeiroDaLista}')
    print(f'Ordenado: [{ordenado}]')
    print(f'O menor valro é: {menorValor}')
    print(f'O Maior valor é: {maiorValor}')
    print(f'O resultado da soma dos elementos do arry é: {somaTodos}')
    
    print(f'inserido: {inserido}')
    arr.removerNaPosicao()
    
    arr.listaVazia()
 
    
    