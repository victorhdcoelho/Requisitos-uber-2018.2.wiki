# Cenário 043 - Realizar Viagem 

### Objetivo: 
* Realizar uma viagem no [aplicativo da Uber](aplicativo).

### Contexto: 
* [Passageiro]((léxico)-passageiro) deseja fazer uma [viagem](viagem)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular,  [Aplicativo](aplicativo), Conexão com a Internet, Localização.

### Episódios: 
* Cenário 010 - Solicitar Viagem
* Passageiro acompanha localização do motorista até chegar ao local de partida
* Passageiro entra no carro
* Passageiro acompanha trajeto pelo celular
* Passageiro é entregue em seu destino escolhido
* Motorista está apto a buscar novos passageiros(pós-condição)

### Restrições: 
* Deve haver [motoristas](motorista) próximos para que o [passageiro]((léxico)-passageiro) consiga fazer a [solicitação de viagem]((léxico)-chamar-um-uber)
* O [passageiro]((léxico)-passageiro) deve ter alguma [forma de pagamento pré-selecionada]((léxico)-forma-de-pagamento-definida)
* Passageiro entra em contato com o motorista caso necessário


### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) seleciona a localização errada