import json


elemento = {
    
    'z' : 3,
    'nome' : 'Lítio',
    'grupo' : 'Metais Alcalinos',
    'densidade' : 0.534
        
}


print(f'Elemento:  {elemento['densidade']}')
elemento['período'] = 1

print(elemento)

pessoas = [
    {"nome": "Ibra", "idade": 22},
    {"nome": "Lara", "idade": 32},
    {"nome": "Flávia", "idade": 30},
    {"nome": "Ramon", "idade": 22}
]



json_string = json.dumps(pessoas, indent=2, ensure_ascii=False)
print(json_string)


# indent=2 deixa formatado e bonito
# ensure_ascii=False mantém os acentos (útil para nomes em português)

