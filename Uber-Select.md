## Cenário 014 - Solicitar Uber Select - V1.0 

### Objetivo: 
* Efetuar uma [viagem](Viagem) mais confortavel sem gastar muito 

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma [viagem](Viagem) confortavel não gastanto tanto
* [Passageiro]((Léxico)-Passageiro) exige [carro]((Léxico)-carro) superior ao ano de 2012
* [Passageiro]((Léxico)-Passageiro) da a preferencia a [viagem](Viagem) 20% mais barata do que uber black

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [carro]((Léxico)-carro) comum com 4 lugares, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) opta por [viagem](Viagem) de qualidade e barata
* [Passageiro]((Léxico)-Passageiro) não pode pagar por uber black

## Cenário 014 - Solicitar Uber Select - V1.1 

### Objetivo: 
* Efetuar uma [viagem](Viagem) mais confortável sem gastar muito 

### Contexto / Pré-Condições: 
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma [viagem](Viagem) confortável sem gastar muito
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((Léxico)-carro), [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) insere o [local de partida]((léxico)-local-de-partida) e [destino]((léxico)-destino-final)
* [Passageiro]((Léxico)-Passageiro) visualiza a descrição do serviço Uber Select
* [Passageiro]((Léxico)-Passageiro) visualiza o preço cobrado pelo serviço
* [Passageiro]((Léxico)-Passageiro) visualiza o tempo estimado da [viagem](viagem)
* [Passageiro]((Léxico)-Passageiro) [solicita viagem]((léxico)-chamar-um-uber) com Uber Select

### Pós-Condições:
* [Motoristas]((Léxico)-Motorista) próximos são notificados

### Restrições:
* [Carro]((Léxico)-carro) superior ao ano de 2012
* Deve haver [motoristas]((Léxico)-Motorista) próximos para que o [passageiro]((Léxico)-Passageiro) consiga fazer a [solicitação]((léxico)-chamar-um-uber)

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Falha na recepção de informações por parte do [motorista]((Léxico)-Motorista)