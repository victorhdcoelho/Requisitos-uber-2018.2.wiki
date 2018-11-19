## Cenário 044 - Visualizar histórico de viagens - V1.0

### Objetivo: 
* Descrever as etapas para visualizar histórico de viagens

### Contexto: 
* [Passageiro]((léxico)-passageiro) deseja ver seu histórico de viagens
* [Passageiro]((léxico)-passageiro) está com o aplicativo aberto na tela inicial

### Atores: 
* [Passageiros]((léxico)-passageiro)

### Recursos: 
* Celular, [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* Cenário 032 - Passageiro abre o menu lateral
* Passageiro seleciona opção "Minhas Viagens"
* Passageiro tem acesso a lista de viagens feitas exibindo algumas informações
* Passageiro clica na viagem desejada
* Passageiro tem acesso a diversas informações e recibo da viagem

### Restrições: 
* O [passageiro]((léxico)-passageiro) não pode interagir com outras áreas do aplicativo enquanto o [menu]((léxico)-menu) está aberto
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet


### Exceções: 
* Celular deixa de funcionar
* [Aplicativo](aplicativo) trava
* O [passageiro]((léxico)-passageiro) interage com alguma área fora do [menu]((léxico)-menu), fazendo com que ele feche

## Cenário 044 - Visualizar histórico de viagens - V1.1

### Objetivo: 
* Visualizar histórico de (viagens)[viagem]

### Contexto: 
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)
* [Passageiro]((léxico)-passageiro) deseja ver seu histórico de (viagens)[viagem]
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphones), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios:
* [Passageiro]((léxico)-passageiro) abre o [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) seleciona opção "Minhas Viagens"
* [Passageiro]((léxico)-passageiro) tem acesso a lista de (viagens)[viagem] feitas exibindo algumas informações
* [Passageiro]((léxico)-passageiro) clica na (viagem)[viagem] desejada

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) tem acesso a diversas informações e recibo da (viagem)[viagem]

### Restrições: 
* O [passageiro]((léxico)-passageiro) não pode interagir com outras áreas do [aplicativo](aplicativo) enquanto o [menu]((léxico)-menu) está aberto
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet


### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* O [passageiro]((léxico)-passageiro) interage com alguma área fora do [menu]((léxico)-menu), fazendo com que ele feche