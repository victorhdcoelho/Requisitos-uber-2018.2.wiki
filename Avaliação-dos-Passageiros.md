## Cenário 006 - Avaliação dos Passageiros - V1.0

### Objetivo:
* [Avaliar]((léxico)-Avaliar) o motorista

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
* [Passageiro]((Léxico)-Passageiro) [avalia o motorista](Avaliação-do-Motorista)
* Média das avaliações do motorista é recalculada (pós-condição)

### Restrições:
* A viagem deve ter sido finalizada
* Deve haver conexão com internet

### Exceções:
* Problemas com o smartphone
* Aplicativo deixa de funcionar

---

## Cenário 006 - Avaliação dos Passageiros - V1.1

### Objetivo:
* [Avaliar o motorista](Avaliação-do-Motorista)

### Contexto / Pré-Condições: 
* [C043 - Realizar Viagem](realizar-viagem)
* Em qualquer localização
* [Motorista]((léxico)-motorista) está apto a [avaliar o passageiro](Avaliação-do-Passageiro)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo), conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((léxico)-destino-final)
* [Passageiro]((Léxico)-Passageiro) abre o [aplicativo](aplicativo)
* [Passageiro]((Léxico)-Passageiro) [avalia o motorista](Avaliação-do-Motorista)

### Pós-Condições:
* Média das avaliações do [motorista]((léxico)-motorista) é recalculada

### Restrições:
* [A viagem deve ter sido finalizada](viagem-finalizada)
* Deve haver conexão com internet

### Exceções:
* [Problemas com o smartphone](problemas-com-o-smartphone)
* [Aplicativo deixa de funcionar](aplicativo-não-funciona)