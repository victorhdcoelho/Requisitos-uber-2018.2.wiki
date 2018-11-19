## Cenário 010 - Solicitar Viagem - V1.0 

### Objetivo: 
* [Solicitar uma viagem]((léxico)-chamar-um-uber) no [aplicativo da Uber](aplicativo).

### Contexto: 
* [Passageiro]((léxico)-passageiro) deseja fazer uma [viagem](viagem)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular,  [Aplicativo](aplicativo), Conexão com a Internet, Localização.

### Episódios: 
* [Passageiro]((léxico)-passageiro) escolhe o [destino final]((léxico)-destino-final)
* [Passageiro]((léxico)-passageiro) escolhe [local de partida]((léxico)-local-de-partida)
* [Passageiro]((léxico)-passageiro) escolhe tipo de carro
* [Passageiro]((léxico)-passageiro) verifica valor da corrida
* [Passageiro]((léxico)-passageiro) verifica tempo estimado da corrida
* [Passageiro]((léxico)-passageiro) confirma solicitação
* Solicitação é enviada aos [motoristas](motorista) próximos (pós-condição)
* [Passageiro]((léxico)-passageiro) recebe dados do motorista quando a viagem é confirmada (pós condição)

### Restrições: 
* Deve haver [motoristas](motorista) próximos para que o [passageiro]((léxico)-passageiro) consiga fazer a [solicitação de viagem]((léxico)-chamar-um-uber)
* O [passageiro]((léxico)-passageiro) deve ter alguma [forma de pagamento pré-selecionada]((léxico)-forma-de-pagamento-definida) (Episódio 4)


### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) seleciona a localização errada

---

## Cenário 010 - Solicitar Viagem - V1.1

### Objetivo: 
* [Solicitar uma viagem]((léxico)-chamar-um-uber) no [aplicativo da Uber](aplicativo)

### Contexto / Pré-Condições: 
* [Passageiro]((léxico)-passageiro) deseja fazer uma [viagem](viagem)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial
* [C031 - Fazer login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((léxico)-motorista)

### Recursos: 
* [Celular](smartphone),  [Aplicativo](aplicativo), Conexão com a Internet, Localização

### Episódios: 
* [Passageiro]((léxico)-passageiro) escolhe o [destino final]((léxico)-destino-final)
* [Passageiro]((léxico)-passageiro) escolhe [local de partida]((léxico)-local-de-partida)
* [Passageiro]((léxico)-passageiro) escolhe tipo de carro
* [Passageiro]((léxico)-passageiro) verifica valor da [viagem](viagem)
* [Passageiro]((léxico)-passageiro) verifica tempo estimado da [viagem](viagem)
* [Passageiro]((léxico)-passageiro) confirma [solicitação]((léxico)-chamar-um-uber)

### Pós-Condições:
* [Solicitação]((léxico)-chamar-um-uber) é enviada aos [motoristas]((léxico)-motorista) próximos
* [Passageiro]((léxico)-passageiro) recebe dados do [motorista]((léxico)-motorista) quando a [viagem](viagem) é confirmada

### Restrições: 
* Deve haver [motoristas](motorista) próximos para que o [passageiro]((léxico)-passageiro) consiga fazer a [solicitação de viagem]((léxico)-chamar-um-uber)
* O [passageiro]((léxico)-passageiro) deve ter alguma [forma de pagamento pré-selecionada]((léxico)-forma-de-pagamento-definida)

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) seleciona a localização errada
* [Passageiro]((léxico)-passageiro) não confirma [solicitação]((léxico)-chamar-um-uber)

### Referências: