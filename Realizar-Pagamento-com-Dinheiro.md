## Cenário 019 - Realizar Pagamento com Dinheiro - V1.0

### Objetivo: 
* Pagar a corrida com dinheiro
### Contexto: 
* Após [solicitar uma viagem](Solicitar-Viagem) é apresentado uma Tela de pagamento.
### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet, Dinheiro em espécie.

### Episódios:  
* [Passageiro]((léxico)-passageiro) inicia o app da Uber.
* [Passageiro]((léxico)-passageiro) solicita um uber.
* [Passageiro]((léxico)-passageiro) define sua localização.
* [Passageiro]((léxico)-passageiro) [define destino final](selecionar-destino-da-viagem).
* [Passageiro]((léxico)-passageiro) é apresentado a tela de Pagamento.
* [Passageiro]((léxico)-passageiro) seleciona Forma de Pagamento em dinheiro.
* [Passageiro]((léxico)-passageiro) aguarda até à chegada no destino final.
* [Passageiro]((léxico)-passageiro) aguarda retorno dos sistema uber com o valor da corrida.
* [Passageiro]((léxico)-passageiro) [realiza pagamento em dinheiro]((léxico)-pagamento-com-dinheiro-realizado).
* Após o passageiro pagar ele aguarda o troco, se não tiver necessidade de troco passageiro, segue com seus afazeres.

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter logado no aplicativo.
* O [passageiro]((léxico)-passageiro) deve ter solicitado uber.
* O [passageiro]((léxico)-passageiro) deve ter chegado ao seu destino.
* O [passageiro]((léxico)-passageiro) deve ter dinheiro em espécie no momento.
### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Falta de dinheiro do passageiro

### Fontes:
* Aplicativo Uber
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Formas de Pagamento na uber - https://www.youtube.com/watch?v=PbYaIOI2doY

## Cenário 019 - Realizar Pagamento com Dinheiro - V1.1

### Objetivo: 
* Pagar a [corrida](viagem) com dinheiro

### Contexto / Pré-Condições: 
* [C046 - Realizar Viagem](realizar-viagem)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet, Dinheiro físico

### Episódios:
* [Passageiro]((léxico)-passageiro) é apresentado à tela de Pagamento
* [Passageiro]((léxico)-passageiro) seleciona Forma de Pagamento em dinheiro
* [Passageiro]((léxico)-passageiro) aguarda até à chegada no [destino final]((léxico)-destino-final)
* [Passageiro]((léxico)-passageiro) aguarda retorno do sistema [Uber]((léxico)-uber) com o valor da [corrida](viagem)
* [Passageiro]((léxico)-passageiro) [realiza pagamento em dinheiro]((léxico)-pagamento-com-dinheiro-realizado)

### Pós-Condições:
* Após o [passageiro]((léxico)-passageiro) realizar o pagamento, ele aguarda o troco, caso este exista

### Restrições: 
* O [motorista]((léxico)-motorista) [finaliza a viagem](viagem-finalizada)
* O [passageiro]((léxico)-passageiro) deve ter dinheiro físico no momento
* Método de pagamento selecionado anteriormente deve ter sido em dinheiro

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Falta de dinheiro do passageiro

### Referências:
* Aplicativo Uber
* Uber Blog - https://www.uber.com/pt-BR/blog/todas-formas-pagamento-uber/
* Formas de Pagamento na uber - https://www.youtube.com/watch?v=PbYaIOI2doY




