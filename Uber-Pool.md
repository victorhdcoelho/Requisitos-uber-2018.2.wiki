## Cenário 012 - Solicitar Uber Pool - v1.0

### Objetivo: 
* Efetuar a viagem compartilhada 

### Contexto: 
* [Passageiro](Passageiro) vê possibilidade de compartilhar uma viagem para baratear o [serviço](Servico) 
* [Passageiro](Passageiro) seleciona destino e quantidade de lugares.
* Carro possui 4 lugares no maximo

### Atores: 
* [Passageiro](Passageiro) e [Motorista](Motorista)

### Recursos: 
* Carro com 4 lugares, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro](Passageiro) possui baixa condição monetaria
* [Passageiro](Passageiro) não se incomoda em compartilhar viagem
* Não mudar o local de destino no meio da viagem (Pós-condição) 

## Cenário 012 - Solicitar Uber Pool - v1.1 

### Objetivo: 
* Efetuar a viagem compartilhada 

### Contexto / Pré-Condições: 
* [Passageiro](Passageiro) vê possibilidade de compartilhar uma viagem para baratear o [serviço](Servico) 
* [Passageiro](Passageiro) seleciona destino e quantidade de lugares
* C031 - Fazer Login

### Atores: 
* [Passageiro](Passageiro) e [Motorista](Motorista)

### Recursos: 
* Carro, [Celular](Smartphone), [Aplicativo](Aplicativo), Conexão com internet

### Episódios: 
* [Passageiro](Passageiro) insere o local de partida e destino
* [Passageiro](Passageiro) visualiza a descrição do serviço Uber Pool
* [Passageiro](Passageiro) visualiza o preço cobrado pelo serviço
* [Passageiro](Passageiro) visualiza o tempo estimado da viagem
* [Passageiro](Passageiro) solicita viagem com Uber Pool

### Pós-Condições:

* Motoristas ao redor são notificados

### Restrições:

* Carro possui 4 lugares disponíveis

### Exceções:

* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [motorista](motorista)