## Cenário 025 - Planejamento do Motorista - V1.0

### Objetivo: 

* Planejamento de uma grade horária de trabalho.

### Contexto: 
* [Motorista]((Léxico)-motorista) fazer um planejamento de trabalho.
* Planejar uma carga horária.

### Atores: 
* [Motorista]((Léxico)-motorista)

### Recursos: 
* [Smartphone](smartphone), [Aplicativo UBER Driver]((Léxico)-aplicativo-motorista), Conexão com a Internet

### Episódios: 

* O [Motorista]((Léxico)-motorista) pode planejar seus horários de trabalho.
* O [Motorista]((Léxico)-motorista) pode especificar os melhores horários para ele, como horários onde há mais uso de [passageiros]((léxico)-passageiro) ou fins de semana.

### Restrições: 
* [Motorista]((Léxico)-motorista) não há uma restrição definida, ele mesmo monta sua grade horária, escolhendo os dias e horas em que trabalha.

### Exceções: 
* O [celular](aplicativo-não-funciona) deixa de funcionar

## Cenário 025 - Planejamento do Motorista - V1.1

### Objetivo: 

* Realizar o planejamento de uma grade horária de trabalho

### Contexto / Pré-Condições: 
* [Motorista]((Léxico)-motorista) fazer um planejamento de rotina
* Planejar uma carga horária
* [C022 - Fazer Login (Motorista)](fazer-login-motorista)

### Atores: 
* [Motorista]((Léxico)-motorista)

### Recursos: 
* [Smartphone](smartphone), [Aplicativo Uber Driver]((Léxico)-aplicativo-motorista), Conexão com a Internet

### Episódios: 

* O [Motorista]((Léxico)-motorista) planeja seus horários de trabalho
* O [Motorista]((Léxico)-motorista) especifica os melhores horários para ele, como horários onde há mais uso de [passageiros]((léxico)-passageiro) ou fins de semana

### Pós-Condições:
* [Motorista]((Léxico)-motorista) executa sua rotina planejada

### Restrições: 
* Conexão com internet
* [Motorista]((Léxico)-motorista) deve ser cadastrado no serviço Uber Driver

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)