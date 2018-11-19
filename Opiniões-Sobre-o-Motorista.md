## Cenário 036 - Opiniões sobre o motorista - V1.0

### Objetivo:
* Realizar uma reclamação sobre a conduta do [Motorista]((Léxico)-Motorista)

### Contexto: 

* Após concluída a [viagem](viagem) e [avaliação](avaliação-do-motorista)
* Em qualquer localização
* [Passageiro]((Léxico)-Passageiro) está apto a fazer a crítica

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e suporte Uber

### Recursos: 
* [Smartphone](smartphone), [aplicativo](avaliação-do-motorista) da Uber, conexão com internet

### Episódios: 
* [Viagem finalizada](viagem-finalizada)
* [Passageiro]((Léxico)-Passageiro) abre o aplicativo
* [Passageiro]((Léxico)-Passageiro) consulta viagem já realizada
* [Passageiro]((Léxico)-Passageiro) acessa Ajuda
* [Passageiro]((Léxico)-Passageiro) emite opinião sobre o motorista
* Suporte da Uber entra em contato com o [Passageiro]((Léxico)-Passageiro) no [aplicativo](aplicativo) 

### Restrições:
* A [viagem](viagem) deve ter sido finalizada
* Deve haver conexão com internet

### Exceções:
* Problemas com o [smartphone](smartphone)
* [Aplicativo](aplicativo) deixa de funcionar

## Cenário 036 - Opiniões sobre o motorista - V1.1

### Objetivo:
* Realizar uma reclamação sobre a conduta do [Motorista]((Léxico)-Motorista)

### Contexto / Pré-Condições: 
* [C043 - Realizar Viagem](realizar-viagem)
* [C06 - Avaliação do Passageiro](avaliação-dos-passageiros)
* [Aplicativo](aplicativo) deve estar aberto na aba Ajuda
* [Passageiro]((Léxico)-Passageiro) está apto a fazer a crítica

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e suporte [Uber]((léxico)-uber)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](avaliação-do-motorista) da [Uber]((léxico)-uber), conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) emite opinião sobre o motorista

### Pós-Condições:
* Suporte da [Uber]((léxico)-uber) entra em contato com o [Passageiro]((Léxico)-Passageiro) no [aplicativo](aplicativo) 

### Restrições:
* Deve haver conexão com internet

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)