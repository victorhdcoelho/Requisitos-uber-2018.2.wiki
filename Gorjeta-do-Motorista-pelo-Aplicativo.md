## Cenário 009 - Gorjeta do Motorista pelo aplicativo - V1.0

### Objetivo:
* Conceder gorjeta ao [motorista]((Léxico)-Motorista)

### Contexto: 

* Sem restrição de local
* Após concluída a viagem
* [Passageiro]((Léxico)-Passageiro) deseja dar gorjeta ao [motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* Smartphone, aplicativo da Uber

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((Léxico)-Destino-Final)
* Viagem finalizada
* [Passageiro]((Léxico)-Passageiro) está apto para dar gorjeta e [avaliar o motorista](Avaliação-do-Motorista)
* [Passageiro]((Léxico)-Passageiro) abre o aplicativo
* [Passageiro]((Léxico)-Passageiro) opta por dar gorjeta
* Uber repassa a gorjeta, em sua totalidade, para o [motorista]((Léxico)-Motorista) (pós-condição)

### Restrições:
* A viagem deve ter sido finalizada
* Deve haver conexão com internet

### Exceções:
* Acidente de trânsito
* Assalto/furto
* Problemas com o smartphone
* Aplicativo deixa de funcionar

## Cenário 009 - Gorjeta do Motorista pelo aplicativo - V1.1

### Objetivo:
* Conceder gorjeta ao [motorista]((Léxico)-Motorista)

### Contexto / Pré-Condições: 
* [C046 - Realizar Viagem](realizar-viagem)
* [Passageiro]((Léxico)-Passageiro) deseja dar gorjeta ao [motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo)

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((Léxico)-Destino-Final)
* [Motorista]((Léxico)-Motorista) [finaliza a viagem](viagem-finalizada)
* [Passageiro]((Léxico)-Passageiro) está apto para dar gorjeta e [avaliar o motorista](Avaliação-do-Motorista)
* [Passageiro]((Léxico)-Passageiro) abre o [aplicativo](aplicativo)
* [Passageiro]((Léxico)-Passageiro) opta por dar gorjeta

### Pós-Condições:
* [Uber]((léxico)-uber) repassa a gorjeta, em sua totalidade, para o [motorista]((Léxico)-Motorista)

### Restrições:
* Sem restrição de local
* [A viagem deve ter sido finalizada](viagem-finalizada)
* Deve haver conexão com internet

### Exceções:
* Acidente de trânsito
* Assalto/furto
* [Problemas com o smartphone](problemas-com-o-smartphone)
* [Aplicativo deixa de funcionar](aplicativo-não-funciona)
