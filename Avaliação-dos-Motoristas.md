## Cenário 007 - Avaliação dos Motoristas - V1.0

### Objetivo:
* [Avaliar]((léxico)-Avaliar) o [Passageiro]((Léxico)-Passageiro)

### Contexto: 

* Após concluída a viagem
* Em qualquer localização
* [Passageiro]((Léxico)-Passageiro) está apto a avaliar o [motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [motorista]((Léxico)-Motorista)

### Recursos: 
* Smartphone, aplicativo da Uber, conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((Léxico)-Destino-Final)
* Viagem finalizada
* [Motorista]((Léxico)-Motorista) abre o aplicativo
* [Motorista]((Léxico)-Motorista) [avalia o passageiro](Avaliação-do-Passageiro)
* Média das avaliações do passageiro é recalculada (pós-condição)

### Restrições:
* A viagem deve ter sido finalizada
* Deve haver conexão com internet

### Exceções:
* Problemas com o smartphone
* Aplicativo deixa de funcionar

---

## Cenário 007 - Avaliação dos Motoristas - V1.1

### Objetivo:
* [Avaliar o passageiro](Avaliação-do-Passageiro)

### Contexto / Pré-Condições:
* [C043 - Realizar Viagem](realizar-viagem)
* Em qualquer localização
* [Passageiro]((Léxico)-Passageiro) está apto a avaliar o [motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((Léxico)-Passageiro) e [motorista]((Léxico)-Motorista)

### Recursos: 
* [Smartphone](smartphone), [aplicativo](aplicativo), conexão com internet

### Episódios: 
* [Passageiro]((Léxico)-Passageiro) chega ao seu [destino]((Léxico)-Destino-Final)
* [Motorista]((Léxico)-Motorista) abre o [aplicativo](aplicativo)
* [Motorista]((Léxico)-Motorista) [avalia o passageiro](Avaliação-do-Passageiro)

### Pós-Condições:
* Média das avaliações do [passageiro]((Léxico)-Passageiro) é recalculada

### Restrições:
* [A viagem deve ter sido finalizada](viagem-finalizada)
* Deve haver conexão com internet

### Exceções:
* [Problemas com o smartphone](problemas-com-o-smartphone)
* [Aplicativo deixa de funcionar](aplicativo-não-funciona)
