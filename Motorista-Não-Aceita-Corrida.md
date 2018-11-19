## Cenário 027 - [Motorista]((léxico)-motorista) não aceita [corrida]((léxico)-corrida) - V1.0

### Objetivo: 
* [Motorista]((léxico)-motorista) não aceita a [corrida]((léxico)-corrida) do [passageiro]((léxico)-passageiro) para leva-lo ao destino e segue viagem.

### Contexto: 
* O [passageiro]((léxico)-passageiro)  [escolher]((léxico)-escolher) local da viagem e tipo de [carro]((léxico)-carro).
* Uber [notifica]((léxico)-notificar) o [Motorista]((léxico)-motorista). 
* [Motorista]((léxico)-motorista) não está disposto a ir ao local de encontro.

### Atores: 
* [passageiro]((léxico)-passageiro), [Motorista]((léxico)-motorista), uber

### Recursos: 
* Internet, aplicativo uber, celular, [carro]((léxico)-carro). 

### Episódios: 
* [Passageiro]((léxico)-passageiro) [pede]((léxico)-pedir) a [corrida]((léxico)-corrida) e a uber [notifica]((léxico)-notificar) o [Motorista]((léxico)-motorista).
* [Motorista]((léxico)-motorista) não aceita a [corrida]((léxico)-corrida) e a uber [notifica]((léxico)-notificar) o [passageiro]((léxico)-passageiro).
* Uber aumenta a porcetagem de viagens não aceitas e [notifica]((léxico)-notificar) ao [Motorista]((léxico)-motorista).

### Restrições: 
* Ter internete.
* Ter aplicativo e ser cadastrado.
* Ter [carro]((léxico)-carro) e saber [dirigir]((léxico)-dirigir). 


### Exceções: 
* Acidente.
* Assalto.
* Sequestro.
* Falta de internete.
* [carro]((léxico)-carro) quebrar. 

## Cenário 027 - Motorista não aceita corrida - V1.1

### Objetivo: 
* [Motorista]((léxico)-motorista) não aceita a [corrida]((léxico)-corrida)

### Contexto: 
* [C010 - Solicitar Viagem](solicitar-viagem)
* [Motorista]((léxico)-motorista) não está disposto a ir ao [local de partida]((léxico)-local-de-partida)

### Atores: 
* [Passageiro]((léxico)-passageiro), [Motorista]((léxico)-motorista)

### Recursos: 
* Internet, [celular](smartphone), [carro]((léxico)-carro) 

### Episódios: 
* [Motorista]((léxico)-motorista) é [notificado sobre nova corrida]((léxico)-receber-viagem)
* [Motorista]((léxico)-motorista) não aceita nova [corrida](viagem)

### Pós-Condições:
* [Motorista]((léxico)-motorista) está apto a [receber novas solicitações de corrida]((léxico)-receber-viagem)

### Restrições: 
* Ter conexão com a internet
* Estar de acordo com as normas do aplicativo

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Falha na recepção de informações por parte do [Motorista]((Léxico)-Motorista)