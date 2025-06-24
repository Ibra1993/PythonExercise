

# Sintaxe: lambda argumnentos: expressão


quadrado = lambda x: x**2

for i in range(1,11):
    print(quadrado(i))
    

par = lambda x: x % 2 == 0
print(par(8))

f_c = lambda f: (f - 32) * 5/9

for i in range(1, 30):
    print(f_c(i))    


# Sintaxe map(): map(função, iterável)

num = [1,2,3,4,5,6,7,8,9]
dobro = list(map(lambda x: x*2, num))
print(dobro)

