## Cenário 020 - Realizar Pagamento com Paypal - V1.0

### Objetivo: 
* Pagar a corrida com Paypal
### Contexto: 
* Após [solicitar uma viagem](Solicitar-Viagem) é apresentado uma Tela de pagamento.
### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet, conta no paypal.

### Episódios:  
* [Passageiro]((léxico)-passageiro) inicia o app da Uber.
* [Passageiro]((léxico)-passageiro) solicita um uber.
* [Passageiro]((léxico)-passageiro) define sua localização
* [Passageiro]((léxico)-passageiro) [define destino final](selecionar-destino-da-viagem)
* [Passageiro]((léxico)-passageiro) é apresentado a tela de Pagamento
* [Passageiro]((léxico)-passageiro) seleciona Forma de Pagamento com paypal.
* [Passageiro]((léxico)-passageiro) será direcionado para o site do paypal.
* [Passageiro]((léxico)-passageiro) realizara login no site do paypal.
* [Passageiro]((léxico)-passageiro) escolhera sua forma de pagamento disponível no paypal.
* [Passageiro]((léxico)-passageiro)o aguardará o processamento do pagamento pela uber.
* [Passageiro]((léxico)-passageiro) recebe retorno dos sistema uber com o [pagamento com paypal realizado]((léxico)-pagamento-com-paypal-realizado).
* [Passageiro]((léxico)-passageiro) é transportado até seu destino final.

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter logado no aplicativo.
* O [passageiro]((léxico)-passageiro) deve ter [solicitado uma viagem](Solicitar-Viagem).
* O [passageiro]((léxico)-passageiro) deve ter conta no paypal.

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Pagamento recusado

### Fontes:
* Uber Blog - https://www.uber.com/pt-BR/blog/baixada-santista/pague-seu-uber-com-paypal/
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY
* Forma de pagamento UBER/ PAYPAL - https://www.youtube.com/watch?v=YHar55QnxV8

## Cenário 020 - Realizar Pagamento com Paypal - V1.1

### Objetivo: 
* Pagar a [corrida](viagem) com Paypal

### Contexto / Pré-Condições: 
* [C046 - Realizar Viagem](realizar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet, conta no Paypal

### Episódios:
* [Passageiro]((léxico)-passageiro) é apresentado à tela de Pagamento
* [Passageiro]((léxico)-passageiro) seleciona forma de pagamento com Paypal
* [Passageiro]((léxico)-passageiro) será direcionado para o site do Paypal
* [Passageiro]((léxico)-passageiro) realizará login no site do Paypal
* [Passageiro]((léxico)-passageiro) escolherá sua forma de pagamento disponível no Paypal

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) aguardará o processamento do pagamento pela [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) recebe retorno dos sistema uber com o [pagamento com paypal realizado]((léxico)-pagamento-com-paypal-realizado)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter logado no aplicativo
* O [passageiro]((léxico)-passageiro) deve ter [solicitado uma viagem]((léxico)-chamar-um-uber)
* O [passageiro]((léxico)-passageiro) deve ter conta no Paypal

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Pagamento recusado

### Referências:
* Uber Blog - https://www.uber.com/pt-BR/blog/baixada-santista/pague-seu-uber-com-paypal/
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY
* Forma de pagamento UBER/ PAYPAL - https://www.youtube.com/watch?v=YHar55QnxV8
