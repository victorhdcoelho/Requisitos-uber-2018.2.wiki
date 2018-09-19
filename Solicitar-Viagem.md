# Cenário 010 - Solicitar Viagem 

### Objetivo: 
* [Solicitar uma viagem]((léxico)-chamar-um-uber) no [aplicativo da Uber](aplicativo).

### Contexto: 
* Passageiro deseja fazer uma [viagem](viagem)
* Passageiro está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* Passageiro

### Recursos: 
* Celular,  [Aplicativo](aplicativo), Conexão com a Internet, Localização.

### Episódios: 
* Passageiro escolhe o [destino final]((léxico)-destino-final)
* Passageiro escolhe [local de partida]((léxico)-local-de-partida)
* Passageiro escolhe tipo de carro
* Passageiro verifica valor da corrida
* Passageiro verifica tempo estimado da corrida
* Passageiro confirma solicitação
* Solicitação é enviada aos [motoristas](motorista) próximos (pós-condição)

### Restrições: 
* Deve haver [motoristas](motorista) próximos para que o passageiro consiga fazer a [solicitação de viagem]((léxico)-chamar-um-uber)
* O passageiro deve ter alguma [forma de pagamento pré-selecionada]((léxico)-forma-de-pagamento-definida) (Episódio 4)


### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Passageiro seleciona a localização errada