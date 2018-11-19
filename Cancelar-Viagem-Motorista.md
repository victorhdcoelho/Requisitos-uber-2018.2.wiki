# Cenário 002 - Cancelar Viagem (Motorista) - V1.0

### Objetivo:
* Descrever as etapas do [cancelamento de viagem](cancelar-viagem) por parte do [Motorista]((Léxico)-Motorista).

### Contexto: 
* [Motorista]((Léxico)-Motorista) [confirmou a viagem]((léxico)-confirmar-viagem)
* [Motorista]((Léxico)-Motorista) deseja [cancelar a viagem](cancelar-viagem)
* [Passageiro]((léxico)-passageiro) ainda não entrou no carro do [Motorista]((Léxico)-Motorista)
### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Motorista]((Léxico)-Motorista) solicita cancelamento
* [Motorista]((Léxico)-Motorista) recebe informações acerca do cancelamento
* [Motorista]((Léxico)-Motorista) informa motivo do cancelamento
* [Motorista]((Léxico)-Motorista) confirma cancelamento
* [Motorista]((Léxico)-Motorista) está apto a [receber nova viagem]((léxico)-receber-viagem) (pós-condição)
* [Passageiro]((léxico)-passageiro) recebe a informação da viagem cancelada
* [Passageiro]((léxico)-passageiro) está apto a [solicitar novas viagens]((léxico)-chamar-um-uber) (pós-condição)

### Restrições:
* O [passageiro]((léxico)-passageiro) deve ter [solicitado a viagem]((léxico)-chamar-um-uber)
* O [Motorista]((Léxico)-Motorista) deve ter [confirmado a viagem]((léxico)-confirmar-viagem)
* O índice de viagens canceladas do [Motorista]((Léxico)-Motorista) deve subir

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* Falha na recepção de informações por parte do [passageiro]((léxico)-passageiro)

### Fonte:
https://help.uber.com/h/053be67d-5404-40ba-a54e-9d5c864fe1c8

---

# Cenário 002 - Cancelar Viagem (Motorista) - V1.1

### Objetivo:
* Descrever as etapas do [cancelamento de viagem](cancelar-viagem) por parte do [motorista]((Léxico)-Motorista).

### Contexto / Pré-Condições: 
* [C010 - Solicitar Viagem](solicitar-viagem)
* [Motorista]((Léxico)-Motorista) deseja [cancelar a viagem](cancelar-viagem)
* [Passageiro]((léxico)-passageiro) ainda não entrou no [carro]((léxico)carro) do [Motorista]((Léxico)-Motorista)

### Atores: 
* [Passageiro]((léxico)-passageiro) e [Motorista]((Léxico)-Motorista)

### Recursos: 
* [Carro]((léxico)carro), [Celular](smartphone), [Corrida](viagem), [Aplicativo](aplicativo), Conexão com a Internet

### Episódios: 
* [Motorista]((Léxico)-Motorista) solicita [cancelamento](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) recebe informações acerca do [cancelamento](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) informa motivo do [cancelamento](cancelar-viagem)
* [Motorista]((Léxico)-Motorista) confirma [cancelamento](cancelar-viagem)

### Pós-Condições:
* [Motorista]((Léxico)-Motorista) está apto a [receber nova viagem]((léxico)-receber-viagem)
* [Passageiro]((léxico)-passageiro) recebe a informação da viagem cancelada
* [Passageiro]((léxico)-passageiro) está apto a [solicitar novas viagens]((léxico)-chamar-um-uber)

### Restrições:
* O índice de viagens canceladas do [motorista]((Léxico)-Motorista) deve subir

### Exceções:
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Travamento do aplicativo](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-Uber)
* Falha na recepção de informações por parte do [passageiro]((léxico)-passageiro)
* [Motorista]((Léxico)-Motorista) não confirma [cancelamento](cancelar-viagem)

### Referências:
https://help.uber.com/h/053be67d-5404-40ba-a54e-9d5c864fe1c8