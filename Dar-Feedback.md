## Cenário 042 - Dar feedback ao motorista - V1.0

### Objetivo:
* Avaliar o motorista através de um texto, ajudando-o a melhorar seu serviço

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
* [Passageiro]((Léxico)-Passageiro) seleciona pop-up de avaliação
* [Passageiro]((Léxico)-Passageiro) seleciona escrever nota
* Motorista recebe feedback (pós-condição)

### Restrições:
* A viagem deve ter sido finalizada
* Deve haver conexão com internet

### Exceções:
* Problemas com o smartphone
* Aplicativo deixa de funcionar

## Cenário 042 - Dar feedback ao motorista - V1.0

### Objetivo:
* Avaliar o [motorista]((Léxico)-Motorista) através de um texto, ajudando-o a melhorar seu serviço

### Contexto / Pré-Condições: 
* [C043 - Realizar Viagem](realizar-viagem)
* [Motorista]((Léxico)-Motorista) está apto a [avaliar o passageiro](Avaliação-do-Passageiro)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo), conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) abre o [aplicativo](aplicativo)
* [Passageiro]((Léxico)-Passageiro) visualiza pop-up de avaliação
* [Passageiro]((Léxico)-Passageiro) seleciona escrever nota
* [Passageiro]((Léxico)-Passageiro) escreve nota de avaliação

### Pós-Condições:
* [Motorista]((léxico)-motorista) recebe feedback

### Restrições:
* Sem restrição de local
* [A viagem deve ter sido finalizada](viagem-finalizada)
* Deve haver conexão com internet

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)