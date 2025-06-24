
media = 0;

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = ((nota1 + nota2) / 2)

if (media >= 7):
    
    print('A sua média é {}'.format(media))  
    print("APROVADO!!! PARABÉNS")
    
elif (media >= 5.99 and media <= 6.99):
    
    print('A sua média é {}'.format(media))  
    print("PROVA FINAL!!")    
else:
    
    print('A sua média é {}'.format(media))  
    print("REPROVADO!!")    
    
