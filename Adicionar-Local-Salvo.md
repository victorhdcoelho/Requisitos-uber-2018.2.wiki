## Cenário 004 - Adicionar Local Salvo - V1.0

### Objetivo: 
* Descrever as etapas para [salvar um local]((léxico)-local-salvo) no [aplicativo da Uber](aplicativo).

### Contexto: 
* [Passageiro]((léxico)-passageiro) deseja [salvar um local]((léxico)-local-salvo)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet, Localização

### Episódios: 
* [Passageiro]((léxico)-passageiro) abre [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) abre menu de configurações
* [Passageiro]((léxico)-passageiro) seleciona “Adicionar Local Salvo”
* [Passageiro]((léxico)-passageiro) digita endereço do [local que deseja salvar]((léxico)-local-salvo)
* [Passageiro]((léxico)-passageiro) define nome que deseja dar ao local
* [Passageiro]((léxico)-passageiro) confirma [local salvo]((léxico)-local-salvo)
* [Local salvo]((léxico)-local-salvo) aparece na tela inicial do [aplicativo](aplicativo) (pós-condição)

### Restrições: 
* [Passageiro]((léxico)-passageiro) pode selecionar o local manualmente (Episódio 4)
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet


### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento Uber
* [Passageiro]((léxico)-passageiro) seleciona a localização errada

### Fonte:
https://help.uber.com/pt_BR/h/b5349d6c-2b6b-4065-b250-c2d56192b42c

---

## Cenário 004 - Adicionar Local Salvo - V1.1

### Objetivo: 
* Descrever as etapas para [salvar um local]((léxico)-local-salvo) no [aplicativo da Uber](aplicativo)

### Contexto / Pré-Condições: 
* [Passageiro]((léxico)-passageiro) deseja [salvar um local]((léxico)-local-salvo)
* [Passageiro]((léxico)-passageiro) está com o [aplicativo](aplicativo) aberto na tela inicial
* [C031 - Fazer Login](Fazer-Login-no-Aplicativo-de-Passageiros)

### Atores: 
* [Passageiro]((léxico)-passageiro)

### Recursos: 
* [Celular](smartphone), [Aplicativo](aplicativo), Conexão com a Internet, Localização

### Episódios: 
* [Passageiro]((léxico)-passageiro) abre [menu lateral]((léxico)-menu)
* [Passageiro]((léxico)-passageiro) abre menu de configurações
* [Passageiro]((léxico)-passageiro) seleciona “Adicionar Local Salvo”
* [Passageiro]((léxico)-passageiro) digita endereço do [local que deseja salvar]((léxico)-local-salvo)
* [Passageiro]((léxico)-passageiro) define nome que deseja dar ao local
* [Passageiro]((léxico)-passageiro) confirma [local salvo]((léxico)-local-salvo)

### Pós-Condições:
* [Local salvo]((léxico)-local-salvo) aparece na tela inicial do [aplicativo](aplicativo)

### Restrições: 
* [Passageiro]((léxico)-passageiro) pode selecionar o local manualmente
* O [passageiro]((léxico)-passageiro) deve ter conexão com a internet

### Exceções: 
* [Celular deixa de funcionar](problemas-com-o-smartphone)
* [Aplicativo trava](aplicativo-não-funciona)
* Falha na transmissão de informações para a central de processamento [Uber]((léxico)-uber)
* [Passageiro]((léxico)-passageiro) seleciona a localização errada

### Referências:
https://help.uber.com/pt_BR/h/b5349d6c-2b6b-4065-b250-c2d56192b42c