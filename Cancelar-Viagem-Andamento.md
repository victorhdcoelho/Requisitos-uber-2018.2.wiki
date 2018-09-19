# Cenário 003 - Cancelar Viagem (Em Andamento)

### Objetivo: 
* Descrever as etapas do [cancelamento de uma viagem](cancelar-viagem) que já foi iniciada.

### Contexto: 
* Passageiro [solicitou uma viagem]((léxico)-chamar-um-uber)
* [Motorista](motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* [Motorista](motorista) chegou ao [local de partida]((léxico)-local-de-partida)
* Passageiro [embarcou]((léxico)-viagem-em-andamento)
* Passageiro deseja [cancelar a viagem](cancelar-viagem)

### Atores: 
* Passageiro e [Motorista](motorista)

### Recursos: 
* Carro, [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* Passageiro solicita cancelamento
* Passageiro recebe informações acerca do cancelamento
* Passageiro confirma cancelamento
* [Motorista](motorista) é informado do cancelamento pelo passageiro ou [aplicativo](aplicativo)
* Passageiro para de ser cobrado a partir daquele ponto
* [Motorista](motorista) deixa o passageiro em algum local próximo
* [Motorista](motorista) está apto a [receber novas viagens]((léxico)-receber-viagem)
* Passageiro está apto a [solicitar novas viagens]((léxico)-chamar-um-uber)

### Restrições: 
* O passageiro deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [motorista](motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem)
* O passageiro deve estar [embarcado]((léxico)-viagem-em-andamento)

### Exceções: 
* Celular deixa de funcionar
* Travamento do [aplicativo](aplicativo)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [motorista](motorista)
* Caso o passageiro [cancele a viagem](cancelar-viagem) por acidente, o [motorista](motorista) poderá deixá-lo no [destino final]((léxico)-destino-final) e solicitar um reajuste de valor a Uber.