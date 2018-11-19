## Cenário 037 - Relatar um Acidente - V1.0

### Objetivo:
* Relatar um acidente sofrido pelo [Passageiro]((Léxico)-Passageiro) durante uma [viagem](viagem)

### Contexto: 

* Após concluída a [viagem](viagem) e [avaliação](avaliação-do-motorista)
* Em qualquer localização
* [Passageiro]((Léxico)-Passageiro)/[Motorista]((Léxico)-Motorista) envolvidos em um acidente 

### Atores: 
* [Passageiro]((Léxico)-Passageiro), [Motorista]((Léxico)-Motorista) e suporte Uber

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo) da Uber, conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) abre o aplicativo
* [Passageiro]((Léxico)-Passageiro) consulta viagem já realizada
* [Passageiro]((Léxico)-Passageiro) acessa [Ajuda]((Léxico)-Ajuda)
* [Passageiro]((Léxico)-Passageiro) relata o acidente 
* Suporte da Uber entra em contato com o [Passageiro]((Léxico)-Passageiro) no aplicativo 

### Restrições:
* Acidente deve ter ocorrido
* [Passageiro]((Léxico)-Passageiro)/[Motorista]((Léxico)-Motorista) devem estar envolvidos no acidente

### Exceções:
* Problemas com o [smartphone](smartphone)
* [Aplicativo](aplicativo) deixa de funcionar
* [Passageiro]((Léxico)-Passageiro) não envolvido no acidente
* Acidente não ocorreu

## Cenário 037 - Relatar um acidente - V1.1

### Objetivo:
* Relatar um acidente sofrido pelo [Passageiro]((Léxico)-Passageiro) durante uma [viagem](viagem)

### Contexto / Pré-Condições: 

* [C043 - Realizar Viagem](realizar-viagem)
* [Passageiro]((Léxico)-Passageiro)/[Motorista]((Léxico)-Motorista) envolvidos em um acidente 

### Atores: 
* [Passageiro]((Léxico)-Passageiro), [Motorista]((Léxico)-Motorista) e suporte [Uber]((léxico)-uber)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo), conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) abre o [aplicativo](aplicativo)
* [Passageiro]((Léxico)-Passageiro) [consulta viagem já realizada]((léxicos)-Suas-viagens)
* [Passageiro]((Léxico)-Passageiro) acessa [Ajuda]((Léxico)-Ajuda)
* [Passageiro]((Léxico)-Passageiro) relata o acidente 

### Pós-Condições:
* Suporte da [Uber]((léxico)-uber) entra em contato com o [Passageiro]((Léxico)-Passageiro) no aplicativo 

### Restrições:
* Em qualquer localização
* Acidente deve ter ocorrido
* [Passageiro]((Léxico)-Passageiro)/[Motorista]((Léxico)-Motorista) devem estar envolvidos no acidente

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* [Passageiro]((Léxico)-Passageiro) não envolvido no acidente
* Acidente não ocorreu