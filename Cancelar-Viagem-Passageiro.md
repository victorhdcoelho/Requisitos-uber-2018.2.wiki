## Cenário 001 - Cancelar Viagem (Passageiro) - V1.0
### Objetivo: 
* Descrever as etapas do [cancelamento de viagem](cancelar-viagem) por parte do passageiro.
### Contexto: 
* [Passageiro]((léxico)-passageiro) [solicitou uma viagem]((léxico)-chamar-um-uber)
* [Motorista]((Léxico)-Motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* [Passageiro]((léxico)-passageiro) deseja [cancelar a viagem](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) ainda não chegou ao [local de partida]((léxico)-local-de-partida)
### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](Viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita cancelamento
* [Passageiro]((léxico)-passageiro) recebe informações acerca do cancelamento
* [Passageiro]((léxico)-passageiro) é informado se pagará um valor por [cancelar a viagem](cancelar-viagem) e qual é este valor
* [Passageiro]((léxico)-passageiro) confirma cancelamento
* [Passageiro]((léxico)-passageiro) está apto a [solicitar nova viagem]((léxico)-chamar-um-uber) (pós-condição)
* [Motorista]((Léxico)-Motorista) recebe a informação da [viagem](Viagem) cancelada
* [Motorista]((Léxico)-Motorista) está apto a [receber novas viagens]((léxico)-receber-viagem) (pós-condição)

### Restrições: 
* O [passageiro]((léxico)-passageiro) deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [Motorista]((Léxico)-Motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem) 
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) deve ser aplicada quando o [passageiro]((léxico)-passageiro) [cancela a viagem](cancelar-viagem) mais de 5 minutos depois de chamá-la
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao [passageiro]((léxico)-passageiro), caso o [Motorista]((Léxico)-Motorista) esteja mais de 5 minutos atrasado
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao [passageiro]((léxico)-passageiro), caso o [aplicativo](aplicativo) detecte que o [Motorista]((Léxico)-Motorista) não está se deslocando ao [local partida]((léxico)-local-de-partida)
* [Passageiro]((léxico)-passageiro) que [cancelem muitas viagens](cancelar-viagem) em um curto período de tempo começam a ser taxados por novos cancelamentos, independente das restrições acima
### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [Motorista]((Léxico)-Motorista)

### Fonte:
https://help.uber.com/h/56270015-1d1d-4c08-a460-3b94a090de23

---

## Cenário 001 - Cancelar Viagem (Passageiro) - V1.1

### Objetivo: 
* Descrever as etapas do [cancelamento de viagem](cancelar-viagem) por parte do [passageiro]((léxico)-passageiro)

### Contexto / Pré-Condições: 
* [C010 - Solicitar Viagem](solicitar-viagem)
* [Motorista]((Léxico)-Motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* [Passageiro]((léxico)-passageiro) deseja [cancelar a viagem](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) ainda não chegou ao [local de partida]((léxico)-local-de-partida)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](Viagem), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Passageiro]((léxico)-passageiro) solicita [cancelamento](cancelar-viagem)
* [Passageiro]((léxico)-passageiro) recebe informações acerca do [cancelamento](cancelar-viagem)
* [Passageiro]((léxico)-passageiro) é informado se pagará um valor por [cancelar a viagem](cancelar-viagem) e qual é este valor
* [Passageiro]((léxico)-passageiro) confirma [cancelamento](cancelar-viagem)

### Pós-Condições:
* [Passageiro]((léxico)-passageiro) está apto a [solicitar nova viagem]((léxico)-chamar-um-uber)
* [Motorista]((Léxico)-Motorista) recebe a informação da [viagem](Viagem) [cancelada](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) está apto a [receber novas viagens]((léxico)-receber-viagem)

### Restrições: 
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) deve ser aplicada quando o [passageiro]((léxico)-passageiro) [cancela a viagem](cancelar-viagem) mais de 5 minutos depois de chamá-la
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao [passageiro]((léxico)-passageiro), caso o [Motorista]((Léxico)-Motorista) esteja mais de 5 minutos atrasado
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao [passageiro]((léxico)-passageiro), caso o [aplicativo](aplicativo) detecte que o [Motorista]((Léxico)-Motorista) não está se deslocando ao [local partida]((léxico)-local-de-partida)
* [Passageiro]((léxico)-passageiro) que [cancelem muitas viagens](cancelar-viagem) em um curto período de tempo começam a ser taxados por novos [cancelamentos](cancelar-viagem), independente das restrições acima

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-Uber)
* Falha na recepção de informações por parte do [Motorista]((Léxico)-Motorista)
* [Passageiro]((léxico)-passageiro) não confirma [cancelamento](cancelar-viagem)

### Referências:
https://help.uber.com/h/56270015-1d1d-4c08-a460-3b94a090de23