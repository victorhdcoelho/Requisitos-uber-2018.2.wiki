## Cenário 043 - Realizar Viagem - V1.0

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

## Cenário 043 - Realizar Viagem - V1.1 

### Objetivo: 
* Realizar uma viagem no [aplicativo da Uber](aplicativo).

### Contexto / Pré-Condições: 
* [C010 - Solicitar Viagem](solicitar-viagem)
* [Passageiro]((léxico)-Passageiro) está com o aplicativo aberto

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular,  [Aplicativo](aplicativo), Conexão com a Internet, Localização

### Episódios: 
* [Passageiro]((léxico)-Passageiro) acompanha localização do motorista até chegar ao local de partida
* [Passageiro]((léxico)-Passageiro) é notificado da chegada do motorista
* [Passageiro]((léxico)-Passageiro) entra no carro
* [Passageiro]((léxico)-Passageiro) é entregue em seu destino escolhido

### Pós-Condições:
* [Passageiro]((léxico)-Passageiro) paga a viagem com o método de pagamento selecionado anteriormente
* [Motorista]((léxico)-Motorista) está apto a buscar novos [passageiros]((léxico)-Passageiro)
* [Passageiro]((léxico)-Passageiro) pode solicitar novas viagens

### Restrições: 
* [Passageiro]((léxico)-Passageiro) pode acompanhar o trajeto com a viagem em andamento 

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) não está no local de partida
* [Motorista]((léxico)-Motorista) não busca [passageiro]((léxico)-passageiro)