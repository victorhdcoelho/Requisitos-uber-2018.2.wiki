## Cenário 003 - Cancelar Viagem (Em Andamento) - V1.0

### Objetivo: 
* Descrever as etapas do [cancelamento de uma viagem](cancelar-viagem) que já foi iniciada.

### Contexto: 
* [Passageiro]((léxico)-passageiro) [solicitou uma viagem]((léxico)-chamar-um-uber)
* [Motorista](motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* [Motorista](motorista) chegou ao [local de partida]((léxico)-local-de-partida)
* [Passageiro]((léxico)-passageiro) [embarcou]((léxico)-viagem-em-andamento)
* [Passageiro]((léxico)-passageiro) deseja [cancelar a viagem](cancelar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista](motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita cancelamento
* [Passageiro]((léxico)-passageiro) recebe informações acerca do cancelamento
* [Passageiro]((léxico)-passageiro) confirma cancelamento
* [Motorista](motorista) é informado do cancelamento pelo [passageiro]((léxico)-passageiro) ou [aplicativo](aplicativo)
* [Passageiro]((léxico)-passageiro) para de ser cobrado a partir daquele ponto
* [Motorista](motorista) deixa o [passageiro]((léxico)-passageiro) em algum local próximo
* [Motorista](motorista) está apto a [receber novas viagens]((léxico)-receber-viagem)
* [Passageiro]((léxico)-passageiro) está apto a [solicitar novas viagens]((léxico)-chamar-um-uber)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [motorista](motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem)
* O [passageiro]((léxico)-passageiro) deve estar [embarcado]((léxico)-viagem-em-andamento)

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [motorista](motorista)
* Caso o [passageiro]((léxico)-passageiro) [cancele a viagem](cancelar-viagem) por acidente, o [motorista](motorista) poderá deixá-lo no [destino final]((léxico)-destino-final) e solicitar um reajuste de valor a Uber.

### Fonte:
https://help.uber.com/h/6bec690f-ee35-40ba-96ee-c38a8ae796e0

---

## Cenário 003 - Cancelar Viagem (Em Andamento) - V1.1

### Objetivo: 
* Descrever as etapas do [cancelamento de uma viagem](cancelar-viagem) que já foi iniciada.

### Contexto: 
* C010 - Solicitar Viagem
* [Passageiro]((léxico)-passageiro) deseja [cancelar a viagem](cancelar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista](motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita cancelamento
* [Passageiro]((léxico)-passageiro) recebe informações acerca do cancelamento
* [Passageiro]((léxico)-passageiro) confirma cancelamento
* [Motorista](motorista) é informado do cancelamento pelo [passageiro]((léxico)-passageiro) ou [aplicativo](aplicativo)
* [Passageiro]((léxico)-passageiro) para de ser cobrado a partir daquele ponto
* [Motorista](motorista) deixa o [passageiro]((léxico)-passageiro) em algum local próximo
* [Motorista](motorista) está apto a [receber novas viagens]((léxico)-receber-viagem)
* [Passageiro]((léxico)-passageiro) está apto a [solicitar novas viagens]((léxico)-chamar-um-uber)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [motorista](motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem)
* O [passageiro]((léxico)-passageiro) deve estar [embarcado]((léxico)-viagem-em-andamento)

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [motorista](motorista)
* Caso o [passageiro]((léxico)-passageiro) [cancele a viagem](cancelar-viagem) por acidente, o [motorista](motorista) poderá deixá-lo no [destino final]((léxico)-destino-final) e solicitar um reajuste de valor a Uber

### Referências:
https://help.uber.com/h/6bec690f-ee35-40ba-96ee-c38a8ae796e0