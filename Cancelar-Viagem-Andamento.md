## Cenário 003 - Cancelar Viagem (Em Andamento) - V1.0

### Objetivo: 
* Descrever as etapas do [cancelamento de uma viagem](cancelar-viagem) que já foi iniciada.

### Contexto: 
* [Passageiro]((léxico)-passageiro) [solicitou uma viagem]((léxico)-chamar-um-uber)
* [Motorista]((Léxico)-Motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* [Motorista]((Léxico)-Motorista) chegou ao [local de partida]((léxico)-local-de-partida)
* [Passageiro]((léxico)-passageiro) [embarcou]((léxico)-viagem-em-andamento)
* [Passageiro]((léxico)-passageiro) deseja [cancelar a viagem](cancelar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita cancelamento
* [Passageiro]((léxico)-passageiro) recebe informações acerca do cancelamento
* [Passageiro]((léxico)-passageiro) confirma cancelamento
* [Motorista]((Léxico)-Motorista) é informado do cancelamento pelo [passageiro]((léxico)-passageiro) ou [aplicativo](aplicativo)
* [Passageiro]((léxico)-passageiro) para de ser cobrado a partir daquele ponto
* [Motorista]((Léxico)-Motorista) deixa o [passageiro]((léxico)-passageiro) em algum local próximo
* [Motorista]((Léxico)-Motorista) está apto a [receber novas viagens]((léxico)-receber-viagem)
* [Passageiro]((léxico)-passageiro) está apto a [solicitar novas viagens]((léxico)-chamar-um-uber)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [Motorista]((Léxico)-Motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem)
* O [passageiro]((léxico)-passageiro) deve estar [embarcado]((léxico)-viagem-em-andamento)

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [Motorista]((Léxico)-Motorista)
* Caso o [passageiro]((léxico)-passageiro) [cancele a viagem](cancelar-viagem) por acidente, o [Motorista]((Léxico)-Motorista) poderá deixá-lo no [destino final]((léxico)-destino-final) e solicitar um reajuste de valor a Uber.

### Fonte:
https://help.uber.com/h/6bec690f-ee35-40ba-96ee-c38a8ae796e0

---

## Cenário 003 - Cancelar Viagem (Em Andamento) - V1.1

### Objetivo: 
* Descrever as etapas do [cancelamento de uma viagem](cancelar-viagem) que já foi iniciada.

### Contexto / Pré-Condições: 
* [C010 - Solicitar Viagem](solicitar-viagem)
* [C026 - Motorista Aceita Corrida](motorista-aceita-corrida)
* [Passageiro]((léxico)-passageiro) deseja [cancelar a viagem](cancelar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita [cancelamento](cancelar-viagem)
* [Passageiro]((léxico)-passageiro) recebe informações acerca do [cancelamento](cancelar-viagem)
* [Passageiro]((léxico)-passageiro) confirma [cancelamento](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) é informado do [cancelamento](cancelar-viagem) pelo [passageiro]((léxico)-passageiro) ou [aplicativo](aplicativo)

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) para de ser cobrado a partir daquele ponto
* [Motorista]((Léxico)-Motorista) deixa o [passageiro]((léxico)-passageiro) em algum local próximo
* [Motorista]((Léxico)-Motorista) está apto a [receber novas viagens]((léxico)-receber-viagem)
* [Passageiro]((léxico)-passageiro) está apto a [solicitar novas viagens]((léxico)-chamar-um-uber)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve estar [embarcado]((léxico)-viagem-em-andamento)

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-Uber)
* Falha na recepção de informações por parte do [motorista]((Léxico)-Motorista)
* Caso o [passageiro]((léxico)-passageiro) [cancele a viagem](cancelar-viagem) por acidente, o [Motorista]((Léxico)-Motorista) poderá deixá-lo no [destino final]((léxico)-destino-final) e solicitar um reajuste de valor a [Uber]((léxico)-Uber)

### Referências:
https://help.uber.com/h/6bec690f-ee35-40ba-96ee-c38a8ae796e0