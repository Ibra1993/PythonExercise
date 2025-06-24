
import random

def mensagem():
    print("Minha função executando!! ehehehehe")
    
def aleatorio():
    var = random.randint(1,50)  
    return var;  

def arrayDeAleatorios():
    
    for i in range(5):
        n = random.randint(1,25)
        print(f'Numero gerado: {n}')
    return n