# Cenário 010 - Solicitar Viagem 

### Objetivo: 
* Solicitar uma viagem no aplicativo da Uber.

### Contexto: 
* Passageiro deseja fazer uma viagem
* Passageiro está com o aplicativo aberto na tela inicial

### Atores: 
* Passageiro

### Recursos: 
* Celular,  Aplicativo, Conexão com a Internet, Localização.

### Episódios: 
* Passageiro escolhe o destino final
* Passageiro escolhe local de partida
* Passageiro escolhe tipo de carro
* Passageiro verifica valor da corrida
* Passageiro verifica tempo estimado da corrida
* Passageiro confirma solicitação
* Solicitação é enviada aos motoristas próximos (pós-condição)

### Restrições: 
* Deve haver motoristas próximos para que o passageiro consiga fazer a solicitação de viagem
* O passageiro deve ter alguma forma de pagamento pré-selecionada (Episódio 4)


### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Passageiro seleciona a localização errada