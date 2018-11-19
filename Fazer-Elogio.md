## Cenário 041 - Elogiar Motorista - V1.0

### Objetivo:
* Fazer elogio ao motorista

### Contexto: 
* Após concluída a viagem
* Em qualquer localização
* Motorista está apto a [avaliar o passageiro](Avaliação-do-Passageiro)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* Smartphone, aplicativo da Uber, conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu destino
* Viagem finalizada
* [Passageiro]((Léxico)-Passageiro) abre o aplicativo
* [Passageiro]((Léxico)-Passageiro) seleciona um dos elogios padrões para o motorista
* [Passageiro]((Léxico)-Passageiro) confirma elogio escolhiddo
* Elogio é computado no perfil do motorista (pós-condição)

### Restrições:
* A viagem deve ter sido finalizada
* Deve haver conexão com internet

### Exceções:
* Problemas com o smartphone
* Aplicativo deixa de funcionar

## Cenário 041 - Elogiar Motorista - V1.1

### Objetivo:
* Fazer elogio ao [motorista]((léxico)-motorista)

### Contexto: 
* [C043 - Realizar Viagem](realizar-viagem)
* [Motorista]((léxico)-motorista) está apto a [avaliar o passageiro](Avaliação-do-Passageiro)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo), conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) abre o [aplicativo](aplicativo)
* [Passageiro]((Léxico)-Passageiro) visualiza pop-up de avaliação
* [Passageiro]((Léxico)-Passageiro) seleciona um dos elogios padrões para o [motorista]((léxico)-motorista)
* [Passageiro]((Léxico)-Passageiro) confirma elogio escolhido

### Pós-Condições:
* Elogio é computado no perfil do [motorista]((léxico)-motorista)

### Restrições:
* Sem restrição de local
* [A viagem deve ter sido finalizada](viagem-finalizada)
* Deve haver conexão com internet

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
