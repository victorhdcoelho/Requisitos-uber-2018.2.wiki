## Cenário 017 - Realizar um Pagamento - V1.0

### Objetivo: 
* Pagar corrida.
### Contexto: 
* Após [solicitar uma viagem](Solicitar-Viagem) é apresentado uma Tela de pagamento.
### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita um Uber.
* [Passageiro]((léxico)-passageiro) define o local de partida.
* [Passageiro]((léxico)-passageiro) concorda com o [método de pagamento definido]((léxico)-forma-de-pagamento-definida) como favorito.
* [Passageiro]((léxico)-passageiro) pode alterar método de pagamento.
* [Passageiro]((léxico)-passageiro) realiza pagamento.
* [Passageiro]((léxico)-passageiro) aguarda retorno da operação.
* [Passageiro]((léxico)-passageiro) recebe confirmação de pagamento realizado.

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter logado no aplicativo.
* O [passageiro]((léxico)-passageiro) deve ter [solicitado uma viagem](Solicitar-Viagem).

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Pagamento recusado

### Fontes:
* Aplicativo Uber.
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY

## Cenário 017 - Realizar um Pagamento - V1.1

### Objetivo: 
* [Pagar viagem]((Léxico)-Realizar-um-pagamento)

### Contexto: 
* [C046 - Realizar Viagem](realizar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) concorda com o [método de pagamento definido]((léxico)-forma-de-pagamento-definida) como favorito
* [Passageiro]((léxico)-passageiro) pode alterar método de pagamento
* [Passageiro]((léxico)-passageiro) [realiza pagamento]((Léxico)-Realizar-um-pagamento)

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) aguarda retorno da operação
* [Passageiro]((léxico)-passageiro) recebe confirmação de [pagamento realizado]((Léxico)-Realizar-um-pagamento)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve estar logado no aplicativo
* O [passageiro]((léxico)-passageiro) já deve ter selecionado alguma forma de pagamento, anteriormente

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Pagamento recusado

### Referências:
* Aplicativo Uber
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Formas de Pagamento na Uber - https://www.youtube.com/watch?v=PbYaIOI2doY




