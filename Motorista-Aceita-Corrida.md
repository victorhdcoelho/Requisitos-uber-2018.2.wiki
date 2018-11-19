## Cenário 026 - [Motorista]((léxico)-motorista) aceita [corrida]((léxico)-corrida) - V1.0

### Objetivo: 
* [Motorista]((léxico)-motorista) [aceita]((léxico)-aceitar) a [corrida]((léxico)-corrida) do [passageiro]((léxico)-passageiro) para leva-lo ao [destino]((léxico)-destino-final).

### Contexto: 
* O [passageiro]((léxico)-passageiro)  [escolher]((léxico)-escolher) local da viagem e tipo de [carro]((léxico)-carro).
* Uber [notifica]((léxico)-notificar) o [Motorista]((léxico)-motorista). 
* [Motorista]((léxico)-motorista) está disposto a ir ao local de encontro.

### Atores: 
* [passageiro]((léxico)-passageiro), [Motorista]((léxico)-motorista), uber

### Recursos: 
* Internete, aplicativo uber, celular, [carro]((léxico)-carro). 

### Episódios: 
* [Passageiro]((léxico)-passageiro) [pede]((léxico)-pedir) a [corrida]((léxico)-corrida) e notifica o [Motorista]((léxico)-motorista).
* [Motorista]((léxico)-motorista) aceita a [corrida]((léxico)-corrida) e notifica o [passageiro]((léxico)-passageiro).
* [Motorista]((léxico)-motorista) dar carona ao [passageiro]((léxico)-passageiro).
* [Motorista]((léxico)-motorista) recebe o dinheiro e repassa parte à uber.
* [Motorista]((léxico)-motorista) avalia [passageiro]((léxico)-passageiro).
* [passageiro]((léxico)-passageiro) uber pega carona com [Motorista]((léxico)-motorista) da uber que aceita a [corrida]((léxico)-corrida). 

### Restrições: 
* Ter internet.
* Ter aplicativo e ser cadastrado.
* Ter [carro]((léxico)-carro) e saber [dirigir]((léxico)-dirigir). 


### Exceções: 
* Acidente.
* Assalto.
* Sequestro.
* Falta de internete.
* [carro]((léxico)-carro) quebrar.

--- 

## Cenário 026 - Motorista aceita corrida - V1.1

### Objetivo: 
* [Motorista]((léxico)-motorista) [aceita]((léxico)-aceitar) a [corrida]((léxico)-corrida) do [passageiro]((léxico)-passageiro) para levá-lo ao [destino]((léxico)-destino-final)

### Contexto: 
* [C010 - Solicitar Viagem](solicitar-viagem)
* [Motorista]((léxico)-motorista) está disposto a ir ao [local de partida]((léxico)-local-de-partida)

### Atores: 
* [Passageiro]((léxico)-passageiro), [Motorista]((léxico)-motorista)

### Recursos: 
* Internet, [celular](smartphone), [carro]((léxico)-carro) 

### Episódios: 
* [Motorista]((léxico)-motorista) é notificado sobre nova [corrida](viagem)
* [Motorista]((léxico)-motorista) aceita nova [corrida](viagem)

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) recebe as informações do [motorista]((léxico)-motorista)
* [Motorista]((léxico)-motorista) se desloca até a [localização]((léxico)-local-de-partida) do [passageiro]((léxico)-passageiro)

### Restrições: 
* Ter conexão com a internet
* Estar de acordo com as normas do aplicativo

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* Falha na recepção de informações por parte do [motorista]((Léxico)-Motorista)
