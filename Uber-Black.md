## Cenário 011 - Solicitar Uber Black - V1.0

### Objetivo: 
* Efetuar a [viagem](Viagem) com um transporte de luxo e com maior conforto

### Contexto: 
* [Passageiro]((Léxico)-Passageiro) sente necessidade de ter uma [viagem](Viagem) em um [veiculo](Carro) preto de luxo.
* [Passageiro]((Léxico)-Passageiro) opta por [veiculo](Carro) com conforto interno.
* [Motorista]((Léxico)-Motorista) é profissional.
* [carro]((Léxico)-carro) com máximo três anos de fabricação
* [carro]((Léxico)-carro) ter bancos de couro.
* [carro]((Léxico)-carro) possuir ar condicionado e ter cor preta.
* [Passageiro]((Léxico)-Passageiro) decide ultilizar o [serviço](Servico).

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [carro]((Léxico)-carro) preto de luxo, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) executivo necessita ir a uma [viagem](Viagem) para trabalho
* [Passageiro]((Léxico)-Passageiro) deseja conforto em sua [viagem](Viagem)
* [Passageiro]((Léxico)-Passageiro) possui dinheiro para optar por [serviço](Servico) mais caro
* [Passageiro]((Léxico)-Passageiro) deseja que a [viagem](Viagem) seja feita por [Motorista]((Léxico)-Motorista) profissional

---

## Cenário 011 - Solicitar Uber Black - V1.1

### Objetivo: 
* Efetuar a [viagem](Viagem) com maior conforto

### Contexto / Pré-Condições: 
* [Passageiro]((Léxico)-Passageiro) opta por [veiculo](Carro) com conforto interno
* [Passageiro]((Léxico)-Passageiro) deve estar com o [aplicativo](aplicativo) aberto na tela inicial
* [C031 - Fazer Login](fazer-login-no-aplicativo-de-passageiros)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((Léxico)-carro) de luxo, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) insere o [local de partida]((léxico)-local-de-partida) e destino((léxico)-destino-final)
* [Passageiro]((Léxico)-Passageiro) visualiza a descrição do serviço Uber Black
* [Passageiro]((Léxico)-Passageiro) visualiza o preço cobrado pelo serviço
* [Passageiro]((Léxico)-Passageiro) visualiza o tempo estimado da [viagem](viagem)
* [Passageiro]((Léxico)-Passageiro) [solicita viagem]((léxico)-chamar-um-uber) com Uber Black

### Pós-Condições:
* [Motoristas]((léxicos)-motorista) do serviço Uber Black ao redor são notificados

### Restrições:
* [Carro]((Léxico)-carro) com máximo três anos de fabricação
* [Carro]((Léxico)-carro) ter bancos de couro
* [Carro]((Léxico)-carro) possuir ar condicionado e ter cor preta

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)