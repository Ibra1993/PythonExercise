
from datetime import datetime,  timedelta

nome = input("Digite o seu nome: ")
sobrenome = input("Digite o seu sobrenome: ")
idade = int(input("Digite a sua idade: "))

dias = idade * 365  
nascimento = datetime.now() - timedelta(days=dias)
print("Nome: ", nome)
print("Sobrenome: ", sobrenome)
print("Idade: ", nascimento)