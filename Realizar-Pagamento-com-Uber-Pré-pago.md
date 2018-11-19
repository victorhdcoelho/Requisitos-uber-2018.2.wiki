## Cenário 040 - Realizar Pagamento com Uber Pré-pago - V1.0

### Objetivo: 
* Pagar a corrida com cartão pré-pago uber
### Contexto: 
* O [Passageiro]((léxico)-passageiro) após definir o destino, quer realizar o pagamento da corrida com cartão pré-pago adquirido.
### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet, cartão pré-pago uber.

### Episódios:  
* Passageiro inicia o app da Uber.
* Passageiro solicita um uber.
* Passageiro define sua localização
* Passageiro define destino final
* Passageiro é apresentado a tela de Pagamento
* Passageiro seleciona Forma de Pagamento com uber pré-pago.
* Passageiro aguardará o processamento do pagamento pela uber.
* Passageiro recebe retorno dos sistema uber com o [pagamento com uber pré-pago realizado]((léxico)-pagamento-com-uber-pré-pago-realizado).
* Passageiro é transportado até seu destino final.

### Restrições: 
* O passageiro deve ter logado no aplicativo.
* O passageiro deve ter solicitado uber.

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Falha em autenticar código

### Fontes:
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY
* Como usar cartão pré-pago uber - https://www.youtube.com/watch?v=Hsd1irLzFro

## Cenário 040 - Realizar Pagamento com Uber Pré-pago - V1.1

### Objetivo: 
* Pagar a corrida com cartão pré-pago Uber

### Contexto / Pré-Condições: 
* O [Passageiro]((léxico)-passageiro) após definir o destino, quer realizar o pagamento da corrida com cartão pré-pago adquirido
* [C043 - Realizar Viagem](realizar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet, cartão pré-pago uber

### Episódios:  
* Passageiro é apresentado a tela de pagamento
* Passageiro seleciona forma de pagamento com Uber pré-pago
* Passageiro aguardará o processamento do pagamento pela Uber

### Pós-Condições:
* Passageiro recebe retorno dos sistema uber com o [pagamento com uber pré-pago realizado]((léxico)-pagamento-com-uber-pré-pago-realizado)

### Restrições: 
* O passageiro deve ter logado no aplicativo
* O passageiro deve ter solicitado uber

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Falha em autenticar código

### Referências:
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY
* Como usar cartão pré-pago uber - https://www.youtube.com/watch?v=Hsd1irLzFro



