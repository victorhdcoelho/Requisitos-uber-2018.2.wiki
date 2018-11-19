## Cenário 016 - Adicionar uma Forma de Pagamento - V1.0

### Objetivo: 
* [Definir Forma de Pagamento]((léxico)-forma-de-pagamento-definida)
### Contexto: 
* [Passageiro]((léxico)-passageiro) possui uma forma de pagamento padrão e quer configurar como principal.
### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro)
 inicia o app da Uber.
* [Passageiro]((léxico)-passageiro)
 abre menu lateral.
* [Passageiro]((léxico)-passageiro)
 seleciona Pagamento.
* [Passageiro]((léxico)-passageiro)
 pode [adicionar forma de pagamento]((léxico)-adicionar-forma-de-pagamento): [Dinheiro](realizar-pagamento-com-dinheiro), [Paypal](realizar-pagamento-com-paypal) e [Uber pré-pago](Realizar-pagamento-com-uber-pré-pago)
* Opção de pagamento fica sempre como 1º opção para o [passageiro]((léxico)-passageiro)
.

### Restrições: 
* O [passageiro]((léxico)-passageiro)
 deve estar logado no aplicativo.

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber

### Fontes:
* Aplicativo Uber.
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/

## Cenário 016 - Adicionar uma Forma de Pagamento - V1.1

### Objetivo: 
* [Definir Forma de Pagamento]((léxico)-forma-de-pagamento-definida)

### Contexto / Pré-Condições: 
* [Passageiro]((léxico)-passageiro) deseja adicionar uma nova forma de pagamento
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) inicia o app da Uber
* [Passageiro]((léxico)-passageiro) abre [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) seleciona pagamento
* [Passageiro]((léxico)-passageiro) pode [adicionar forma de pagamento]((léxico)-adicionar-forma-de-pagamento): [Dinheiro](realizar-pagamento-com-dinheiro), [Paypal](realizar-pagamento-com-paypal) e [Uber pré-pago](Realizar-pagamento-com-uber-pré-pago)

### Pós-Condições:
* Opção de pagamento fica sempre como 1º opção para o [passageiro]((léxico)-passageiro)
.

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve estar logado no aplicativo
* O [passageiro]((léxico)-passageiro) deve inserir informações válidas

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)

### Referências:
* Aplicativo Uber
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/


