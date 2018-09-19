# Cenário 001 - Cancelar Viagem (Passageiro) 
### Objetivo: 
* Descrever as etapas do [cancelamento de viagem](cancelar-viagem) por parte do passageiro.
### Contexto: 
* Passageiro solicitou uma viagem
* Motorista confirmou a viagem
* Passageiro deseja [cancelar a viagem](cancelar-viagem)
* Motorista ainda não chegou ao local de partida
### Atores: 
* Passageiro e Motorista

### Recursos: 
* Carro, Celular, [Corrida](Viagem), Aplicativo, Conexão com a Internet.

### Episódios: 
* Passageiro solicita cancelamento
* Passageiro recebe informações acerca do cancelamento
* Passageiro é informado se pagará um valor por [cancelar a viagem](cancelar-viagem) e qual é este valor
* Passageiro confirma cancelamento
* Passageiro está apto a solicitar nova [viagem](Viagem) (pós-condição)
* Motorista recebe a informação da [viagem](Viagem) cancelada
* Motorista está apto a receber novas [viagens](Viagem) (pós-condição)

### Restrições: 
* O passageiro deve ter solicitado a viagem
* O motorista deve ter confirmado a viagem
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) deve ser aplicada quando o passageiro cancela a viagem mais de 5 minutos depois de chamá-la
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao passageiro, caso o motorista esteja mais de 5 minutos atrasado
* A [taxa de cancelamento]((léxico)-taxa-de-cancelamento) não deve ser aplicada ao passageiro, caso o aplicativo detecte que o motorista não está se deslocando ao local partida
* Passageiros que [cancelem muitas viagens](cancelar-viagem) em um curto período de tempo começam a ser taxados por novos cancelamentos, independente das restrições acima
### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do motorista


