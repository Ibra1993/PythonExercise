import mod_func as mf # imprtação da função
import numpy as np

if __name__ == '__main__':
    mf.mensagem()
    aleatorio = mf.aleatorio()
    muitosaleatorios = mf.arrayDeAleatorios()
    
    L = np.array([2,45,67,8,9,0,65,43,98])  
    print(L)
    print(aleatorio)
    print(muitosaleatorios)
