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
* Efetuar uma viagem pelo serviço Uber X

### Contexto / Pré-Condições: 
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma viagem pagando preço acessível
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)
* Passageiro deve estar na tela inicial do aplicativo

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [carro]((Léxico)-carro), [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com internet

### Episódios: 

* [Passageiro]((Léxico)-Passageiro) insere o local de partida e destino
* [Passageiro]((Léxico)-Passageiro) visualiza a descrição do serviço Uber X
* [Passageiro]((Léxico)-Passageiro) visualiza o preço cobrado pelo serviço
* [Passageiro]((Léxico)-Passageiro) visualiza o tempo estimado da viagem
* [Passageiro]((Léxico)-Passageiro) solicita viagem com Uber X

### Pós-Condições:
* Motoristas próximos são notificados

### Restrições:
* Deve haver motoristas próximos para que o passageiro consiga fazer a solicitação

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [Motorista]((Léxico)-Motorista)