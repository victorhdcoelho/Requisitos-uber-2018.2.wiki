## Cenário 008 - Gorjeta do Motorista em Dinheiro - V1.0

### Objetivo:
* Conceder gorjeta ao [motorista]((Léxico)-Motorista)

### Contexto: 

* Ainda no veículo do [motorista]((Léxico)-Motorista)
* Após concluída a viagem
* [Passageiro]((Léxico)-Passageiro) deseja dar gorjeta ao [motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* Dinheiro

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((Léxico)-Destino-Final)
* Viagem finalizada
* [Passageiro]((Léxico)-Passageiro) opta por dar gorjeta ao [motorista]((Léxico)-Motorista)
* [Passageiro]((Léxico)-Passageiro) entrega gorjeta ao [motorista]((Léxico)-Motorista)

### Restrições:
* A viagem deve ter sido finalizada

### Exceções:
* Acidente de trânsito
* Assalto/furto

## Cenário 008 - Gorjeta do Motorista em Dinheiro - V1.1

### Objetivo:
* Conceder gorjeta ao [motorista]((Léxico)-Motorista)

### Contexto / Pré-Condições: 

* Ainda no [veículo]((léxico)-carro) do [motorista]((Léxico)-Motorista)
* [C043 - Realizar Viagem](realizar-viagem)
* [Passageiro]((Léxico)-Passageiro) deseja dar gorjeta ao [motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [motorista]((Léxico)-Motorista)

### Recursos: 
* Dinheiro

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((Léxico)-Destino-Final)
* [Motorista]((Léxico)-Motorista) [finaliza viagem](viagem-finalizada)
* [Passageiro]((Léxico)-Passageiro) opta por dar gorjeta ao [motorista]((Léxico)-Motorista)
* [Passageiro]((Léxico)-Passageiro) entrega gorjeta ao [motorista]((Léxico)-Motorista)

### Pós-Condições:
* [Motorista]((Léxico)-Motorista) recebe a gorjeta

### Restrições:
* [A viagem deve ter sido finalizada](viagem-finalizada)

### Exceções:
* Acidente de trânsito
* Assalto/furto

