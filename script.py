import re

file = open ('Cancelar-Viagem-Andamento.md', 'r')
string = file.readlines()

string = re.sub(r'passageiro','[passageiro]((léxico)-passageiro)',string)

print(string)