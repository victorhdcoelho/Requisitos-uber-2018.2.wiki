## Cenário 013 - Solicitar Uber X - V1.0

### Objetivo: 
* Efetuar uma viagem comum 

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma viagem comum pagando preço acessível

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [carro]((Léxico)-carro) comum com 4 lugares, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) opta por viagem comum 

## Cenário 013 - Solicitar Uber X - V1.1

### Objetivo: 
* Efetuar uma [viagem](viagem) pelo serviço Uber X

### Contexto / Pré-Condições: 
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma [viagem](viagem) pagando preço acessível
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)
* [Passageiro]((Léxico)-Passageiro) deve estar na tela inicial do [aplicativo](aplicativo)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((Léxico)-carro), [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com internet

### Episódios: 

* [Passageiro]((Léxico)-Passageiro) insere o [local de partida]((léxico)-local-de-partida) e destino]((léxico)-destino-final)
* [Passageiro]((Léxico)-Passageiro) visualiza a descrição do serviço Uber X
* [Passageiro]((Léxico)-Passageiro) visualiza o preço cobrado pelo serviço
* [Passageiro]((Léxico)-Passageiro) visualiza o tempo estimado da [viagem](viagem)
* [Passageiro]((Léxico)-Passageiro) [solicita viagem]((léxico)-chamar-um-uber) com Uber X

### Pós-Condições:
* [Motoristas]((léxicos)-motorista) próximos são notificados

### Restrições:
* Deve haver [motoristas]((léxicos)-motorista) próximos para que o [passageiro]((Léxico)-Passageiro) consiga fazer a [solicitação]((léxico)-chamar-um-uber)

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Falha na recepção de informações por parte do [motorista]((Léxico)-Motorista)