## Cenário 035 - Escolher o Tipo de Carro - V1.0

### Objetivo: 
* Descrever as etapas para escolher o tipo de carro que deseja

### Contexto: 
* [Passageiro]((léxico)-passageiro) já escolheu seu destino, agora quer escolher a opção de carro
* [Passageiro]((léxico)-passageiro) está com o aplicativo aberto na tela de opção de escolha de carro

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* Celular, Aplicativo, Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) escolhe o destino
* [Passageiro]((léxico)-passageiro) se depara com a tela de opção de tipo de carro, onde aparece o preço de cada uma das opções
* [Passageiro]((léxico)-passageiro) escolhe entre Uber Black, Uber Pool, Uber X, Uber Select e Uber SUV
* [Passageiro]((léxico)-passageiro) depois de escolher o carro entra automaticamente na tela de escolher o local de partida (pós-condição)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve escolher entre as opções existentes
* O [passageiro]((léxico)-passageiro) deve confirmar o tipo de carro
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet

### Exceções: 
* Celular deixa de funcionar
* Aplicativo trava
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) não seleciona nenhuma opção de carro

## Cenário 035 - Escolher o Tipo de Carro - V1.1

### Objetivo: 
* Escolher o tipo de [carro]((léxico)-carro) desejado

### Contexto: 
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)
* [Passageiro]((léxico)-passageiro) já escolheu seu [destino]((léxico)-destino-final)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela de opção de escolha de [carro]((léxico)-carro)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios:
* [Passageiro]((léxico)-passageiro) visualiza o preço de cada uma das opções de [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) escolhe entre Uber Black, Uber Pool, Uber X, Uber Select e Uber SUV

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) entra automaticamente na tela de escolher o [local de partida]((léxico)-local-de-partida)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve escolher entre as opções existentes
* O [passageiro]((léxico)-passageiro) deve confirmar o tipo de [carro]((léxico)-carro)
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) não seleciona nenhuma opção de [carro]((léxico)-carro)