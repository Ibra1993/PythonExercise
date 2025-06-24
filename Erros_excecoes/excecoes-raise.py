
from math import sqrt


if __name__=='__main__':
    
    try:
        num = int(input('Digite um numero positivo: '))
        if num < 0:
           raise ArithmeticError
    except ArithmeticError:
        print('Foi fornecido um número negativo!')
    else:
        print(f'A raíz quadrada de {num} é {sqrt(num)}') 
    finally:
        print(f'Fim de cálculo.')
        
        
        