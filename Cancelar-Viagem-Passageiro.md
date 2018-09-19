# Cenário 001 - Cancelar Viagem (Passageiro) 
### Objetivo: 
* Descrever as etapas do [cancelamento de viagem](cancelar-viagem) por parte do passageiro.
### Contexto: 
* Passageiro [solicitou uma viagem]((léxico)-chamar-um-uber)
* [Motorista](motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* Passageiro deseja [cancelar a viagem](cancelar-viagem)
* [Motorista](motorista) ainda não chegou ao [local de partida]((léxico)-local-de-partida)
### Atores: 
* Passageiro e [Motorista](motorista)

### Recursos: 
* Carro, [Celular](smartphone), [Corrida](Viagem), [Aplicativo](aplicativo), Conexão com a Internet.

### Episódios: 
* Passageiro solicita cancelamento
* Passageiro recebe informações acerca do cancelamento
* Passageiro é informado se pagará um valor por [cancelar a viagem](cancelar-viagem) e qual é este valor
* Passageiro confirma cancelamento
* Passageiro está apto a [solicitar nova viagem]((léxico)-chamar-um-uber) (pós-condição)
* [Motorista](motorista) recebe a informação da [viagem](Viagem) cancelada
* [Motorista](motorista) está apto a [receber novas viagens]((léxico)-receber-viagem) (pós-condição)

### Restrições: 
* O passageiro deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [motorista](motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem) 
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) deve ser aplicada quando o passageiro [cancela a viagem](cancelar-viagem) mais de 5 minutos depois de chamá-la
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao passageiro, caso o [motorista](motorista) esteja mais de 5 minutos atrasado
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao passageiro, caso o [aplicativo](aplicativo) detecte que o [motorista](motorista) não está se deslocando ao [local partida]((léxico)-local-de-partida)
* Passageiros que [cancelem muitas viagens](cancelar-viagem) em um curto período de tempo começam a ser taxados por novos cancelamentos, independente das restrições acima
### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [motorista](motorista)


