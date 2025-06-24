
n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))

try:
    
   r = round(n1 / n2, 2)
   
except ZeroDivisionError:
    
    print('Não foi posível dividir por zerro!')
    
else:
    
    print(f'Resultado: {r}')
    
    
    




