
lista = [3,6,7,90,-230, -34]
palavra = ['Lara', 'Ibra', 'Flávia', 'Ramon', 'Jaqueline']

busca = int(input("Digite o nome que deseja buscar: "))
resposta = 0
  
for item in lista:
    
    if busca in lista:
        resposta = 1
    else:
         resposta = 0
         
    print([item])

    
if (resposta == 1):
    print(f'O valor  ESTÁ na lista')
else:
    print(f'O valor NÃO está na lista')
    
    
print("\n\n")
retorno  =  False
chave = input("Digite a palavra: ")

for i in palavra:
    if chave in palavra:
        retorno = True
    else:
        retorno = False
    print([i])  
    
if(retorno == True):
    print(f"A palavra {chave} está na lista")
else:
    print(f'A palavra{chave} NÃO está na lista')    

      
    
   