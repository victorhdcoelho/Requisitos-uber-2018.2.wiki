## Cenário 034 - Selecionar o Destino da Viagem - V1.0

### Objetivo: 
* Descrever como o [passageiro]((léxico)-passageiro) pode escolher por meio do [aplicativo](aplicativo) para onde ele quer ir utilizando o uber.

### Contexto: 
* [Passageiro]((léxico)-passageiro) deseja escolher o [destino]((léxico)-destino-final) da [viagem](viagem)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* [Passageiros]((léxico)-passageiro)

### Recursos: 
* Celular, [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* O [passageiro]((léxico)-passageiro) pode escolher entre ir a um lugar já registrado no histórico de pesquisa ou então digitar um novo lugar
* O [passageiro]((léxico)-passageiro) então cai na parte de escolher o tipo de [carro]((léxico)-carro) (pós-condição)

### Restrições: 
* Passageiro deve escolher necessariamente um destino
* O passageiro deve ter conexão com a internet

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* Passageiro digita lugar que não existe

## Cenário 034 - Selecionar o Destino da Viagem - V1.1

### Objetivo: 
* [Passageiro]((léxico)-passageiro) selecionar o [destino]((léxico)-destino-final) da [viagem](viagem)

### Contexto / Pré-Condições: 
* [Passageiro]((léxico)passageiro) deseja escolher o [destino]((léxico)-destino-final) da [viagem](viagem)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* O [passageiro]((léxico)-passageiro) pode escolher entre ir a um lugar já registrado no histórico de pesquisa ou então digitar um novo lugar

### Pós-Condições:
* O [passageiro]((léxico)-passageiro) é direcionado para a parte de escolher o tipo de [carro]((léxico)-carro)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) digita lugar que não existe