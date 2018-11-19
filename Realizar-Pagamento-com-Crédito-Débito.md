## Cenário 039 - Realizar Pagamento com Crédito/Débito - V1.0

### Objetivo: 
* Pagar a corrida com Crédito/Débito
### Contexto: 
* O [Passageiro]((léxico)-passageiro) após solicitar o carro tem em sua disposição Cartões de Crédito/Débito como forma de pagamento.
### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet, cartão de Crédito/Débito.

### Episódios:  
* [Passageiro]((léxico)-passageiro) inicia o app da Uber.
* [Passageiro]((léxico)-passageiro) solicita um uber.
* [Passageiro]((léxico)-passageiro) define sua localização
* [Passageiro]((léxico)-passageiro) define destino final
* [Passageiro]((léxico)-passageiro) é apresentado a tela de Pagamento
* [Passageiro]((léxico)-passageiro) seleciona Forma de Pagamento com crédito/débito.
* [Passageiro]((léxico)-passageiro) aguardará o processamento do pagamento pela uber.
* [Passageiro]((léxico)-passageiro) recebe retorno dos sistema uber com o [pagamento com crédito/débito realizado]((léxico)-pagamento-com-crédito-débito-realizado).
* [Passageiro]((léxico)-passageiro) é transportado até seu destino final.

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter logado no aplicativo.
* O [passageiro]((léxico)-passageiro) deve ter solicitado uber.

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Pagamento recusado

### Fontes:
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY

## Cenário 039 - Realizar Pagamento com Crédito/Débito - V1.1

### Objetivo: 
* Pagar a [corrida](viagem) com Crédito/Débito

### Contexto: 
* O [Passageiro]((léxico)-passageiro) após solicitar o [carro]((léxico)-carro) tem em sua disposição Cartões de Crédito/Débito como forma de pagamento
* [C043 - Realizar Viagem](realizar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet, cartão de Crédito/Débito

### Episódios:  
* [Passageiro]((léxico)-passageiro) é apresentado a tela de Pagamento
* [Passageiro]((léxico)-passageiro) seleciona forma de pagamento com crédito/débito
* [Passageiro]((léxico)-passageiro) aguardará o processamento do pagamento pela [Uber]((léxico)-uber)

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) recebe retorno do sistema [Uber]((léxico)-uber) com o [pagamento com crédito/débito realizado]((léxico)-pagamento-com-crédito-débito-realizado)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter logado no aplicativo
* O [passageiro]((léxico)-passageiro) deve ter solicitado [Uber]((léxico)-uber)

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Pagamento recusado

### Referências:
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY