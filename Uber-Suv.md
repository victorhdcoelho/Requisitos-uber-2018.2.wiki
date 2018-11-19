## Cenário 015 - Solicitar Uber SUV - V1.0

### Objetivo: 
* Efetuar uma [viagem](Viagem) de luxo com grupo de até 6 pessoas 

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) está em grupo
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma [viagem](Viagem) em grupo
* Grupo do [Passageiro]((Léxico)-Passageiro) opta por um [carro]((Léxico)-carro) luxuoso com conforto
* [Passageiros](Passageiro)  preferem [Motorista]((Léxico)-Motorista) profissional
* [Passageiro]((Léxico)-Passageiro) da a preferencia a [viagem](Viagem) mais cara

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [carro]((Léxico)-carro) preto de luxo com 6 lugares, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) com grupo deseja efetuar uma [viagem](Viagem) em [carro]((Léxico)-carro) de luxo
* [Passageiros](Passageiro) possuem posição aquisitiva para pagar pelo [serviço](Servico)
* [Passageiros](Passageiro) podem dividir as despesas entre si para o [serviço](Servico) não ficar tão caro
* [Passageiros](Passageiro) chegando de [viagem](Viagem) com bastante mala

## Cenário 015 - Solicitar Uber SUV - V1.1

### Objetivo: 
* Efetuar uma [viagem](Viagem) de luxo com grupo de até 6 pessoas 

### Contexto / Pré-Condições:
* [Passageiro]((Léxico)-Passageiro) deseja fazer uma [viagem](Viagem) em grupo
* Grupo do [Passageiro]((Léxico)-Passageiro) opta por um [carro]((Léxico)-carro) SUV
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((Léxico)-carro) SUV, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) insere o [local de partida]((léxico)-local-de-partida) e [destino]((léxico)-destino-final)
* [Passageiro]((Léxico)-Passageiro) visualiza a descrição do serviço Uber SUV
* [Passageiro]((Léxico)-Passageiro) visualiza o preço cobrado pelo serviço
* [Passageiro]((Léxico)-Passageiro) visualiza o tempo estimado da [viagem](viagem)
* [Passageiro]((Léxico)-Passageiro) [solicita viagem]((léxico)-chamar-um-uber) com Uber SUV

### Pós-Condições:
* [Motoristas]((Léxico)-Motorista) próximos são notificados

### Restrições:
* [Carro]((Léxico)-carro) deve possuir 6 lugares
* [Carro]((Léxico)-carro) deve possuir porta-malas com alto volume
* Deve haver [motoristas]((Léxico)-Motorista) próximos para que o [passageiro]((Léxico)-Passageiro) consiga fazer a [viagem](viagem)

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber][Uber]((léxico)-uber)
* Falha na recepção de informações por parte do [motorista]((Léxico)-Motorista)